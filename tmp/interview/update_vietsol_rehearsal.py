from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_rehearsal_checked.pptx")
original_hash = "1d160f32765a3089ba6c5c56924a4b938cbd28e7bd70e110151cc1f9a83f6290"
data = json.loads(Path("tmp/interview/vietsol_rehearsal.json").read_text(encoding="utf-8"))
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}

assert len(data) == 23 and sum(row[0] for row in data) == 900
assert sha256(source.read_bytes()).hexdigest() == original_hash, "PowerPoint file changed"

def clock(seconds):
    minutes, rest = divmod(seconds, 60)
    return f"{minutes:02}:{rest:02}"

rows = {}
start = 0
for i, (duration, cue, speech) in enumerate(data, 1):
    end = start + duration
    rows[f"ppt/notesSlides/notesSlide{i}.xml"] = [
        f"{clock(start)} – {clock(end)}  |  {duration} giây",
        f"NHÌN NHANH · {cue}", speech,
    ]
    start = end

def notes_body(root):
    shape, = root.xpath(".//p:sp[p:nvSpPr/p:nvPr/p:ph/@type='body']", namespaces=ns)
    return shape.find("p:txBody", ns)

def para_text(paragraph):
    return "".join(paragraph.xpath(".//a:t/text()", namespaces=ns))

def verify():
    with ZipFile(source) as old, ZipFile(draft) as new:
        assert new.testzip() is None and new.namelist() == old.namelist()
        assert {part for part in old.namelist() if old.read(part) != new.read(part)} == set(rows)
        for name, values in rows.items():
            body = notes_body(etree.fromstring(new.read(name)))
            texts = [para_text(p) for p in body.findall("a:p", ns)]
            assert [value for value in texts if value][:3] == values

if argv[1:] == ["--save"]:
    verify()
    payload = draft.read_bytes()
    source.write_bytes(payload)
    assert source.read_bytes() == payload
    print("Saved and verified the notes on 23 slides, timed from 00:00 to 15:00.")
else:
    with ZipFile(source) as old, ZipFile(draft, "w") as new:
        for item in old.infolist():
            xml = old.read(item)
            if item.filename in rows:
                root = etree.fromstring(xml)
                body = notes_body(root)
                existing = body.findall("a:p", ns)
                prototype = next(p for p in existing if p.find("a:r/a:t", ns) is not None)
                sources = [deepcopy(p) for p in existing if para_text(p).startswith("Nguồn –")]
                style = deepcopy(prototype.find("a:r/a:rPr", ns))
                for paragraph in existing:
                    body.remove(paragraph)
                timing, cue, speech = rows[item.filename]
                for value, bold in ((timing, True), (cue, True), ("", False), (speech, False)):
                    paragraph = etree.SubElement(body, f"{{{ns['a']}}}p")
                    run = etree.SubElement(paragraph, f"{{{ns['a']}}}r")
                    if style is not None:
                        props = deepcopy(style)
                        props.set("lang", "vi-VN")
                        props.set("b", str(int(bold)))
                        props.attrib.pop("err", None)
                        run.append(props)
                    etree.SubElement(run, f"{{{ns['a']}}}t").text = value
                for paragraph in sources:
                    body.append(paragraph)
                xml = etree.tostring(root)
            new.writestr(item, xml)
    verify()
    print("Verified 23 notes. Slide content is byte-identical.")
