from hashlib import sha256
from pathlib import Path
import re
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_wording_checked.pptx")
expected_hash = "273927f81d9781330ce068f55075ff646d9d1acc1e942b7cab7bc726ab7542e8"
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
parts = re.compile(r"ppt/(slides/slide|notesSlides/notesSlide)\d+\.xml")
replacements = {
    "đường bao bo mạch": "đường bao mạch in",
    "trên cùng một bo": "trên cùng một mạch",
    "Bo đục lỗ": "Mạch đục lỗ",
    "Kiểm tra bo khi cấp nguồn lần đầu": "Kiểm tra mạch khi cấp nguồn lần đầu",
    "Bo chưa cấp nguồn": "Mạch chưa cấp nguồn",
    "trên bo thử": "trên mạch thử",
    "toàn bo Node": "toàn bộ mạch Node",
    "đưa bo vào hoạt động": "đưa mạch vào hoạt động",
    "Đưa bo vào hoạt động": "Đưa mạch vào hoạt động",
    "board outline": "đường bao mạch in",
    "trên bo có": "trên mạch in có",
    "hai bo mạch thực tế": "hai mạch thực tế",
    "bo Node": "mạch Node",
    "trên bo đục lỗ": "trên mạch đục lỗ",
}
match = re.compile("|".join(map(re.escape, replacements)))
old_word = re.compile(r"\b(?:bo|board)\b", flags=re.IGNORECASE)

def paragraphs(xml):
    root = etree.fromstring(xml)
    return root, root.findall(".//a:p", ns)

def content(p):
    return "".join(p.xpath(".//a:t/text()", namespaces=ns))

def replace(p):
    nodes = p.findall(".//a:t", ns)
    raw = content(p)
    hits = list(match.finditer(raw))
    for hit in reversed(hits):
        cursor = 0
        inserted = False
        for node in nodes:
            current = node.text or ""
            end = cursor + len(current)
            if hit.start() < end and hit.end() > cursor:
                start_index = max(0, hit.start() - cursor)
                end_index = min(len(current), hit.end() - cursor)
                node.text = current[:start_index] + (replacements[hit.group()] if not inserted else "") + current[end_index:]
                inserted = True
            cursor = end
            if cursor >= hit.end():
                break
    assert content(p) == match.sub(lambda m: replacements[m.group()], raw)
    return len(hits)

def verify():
    with ZipFile(source) as original, ZipFile(draft) as checked:
        assert original.namelist() == checked.namelist()
        assert checked.testzip() is None
        changed = []
        for name in original.namelist():
            old, new = original.read(name), checked.read(name)
            if not parts.fullmatch(name):
                assert old == new
                continue
            _, old_p = paragraphs(old)
            _, new_p = paragraphs(new)
            assert len(old_p) == len(new_p)
            for before, after in zip(old_p, new_p, strict=True):
                assert match.sub(lambda m: replacements[m.group()], content(before)) == content(after)
                assert not old_word.search(content(after)), (name, content(after))
            if old != new:
                changed.append(name)
        return changed

assert sha256(source.read_bytes()).hexdigest() == expected_hash, "The source file changed"
if argv[1:] == ["--save"]:
    changed = verify()
    payload = draft.read_bytes()
    source.write_bytes(payload)
    assert source.read_bytes() == payload
    print(f"Saved {len(changed)} updated slide or notes parts.")
else:
    with ZipFile(source) as original, ZipFile(draft, "w") as checked:
        total = 0
        for item in original.infolist():
            xml = original.read(item)
            if parts.fullmatch(item.filename):
                root, ps = paragraphs(xml)
                count = sum(replace(p) for p in ps)
                if count:
                    total += count
                    xml = etree.tostring(root)
            checked.writestr(item, xml)
    print(f"Verified {total} replacements across {len(verify())} parts.")
