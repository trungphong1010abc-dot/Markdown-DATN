from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree
from xml.sax.saxutils import escape
from zipfile import ZipFile
import hashlib
import os
import re

deck = Path("Phong_van/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
part = "ppt/notesSlides/notesSlide2.xml"
expected = "dc6ed0647eda1504eaff3ece210373207321ba1964e6cdb61e9f71413a61733f"
paragraphs = (
    "Anh chị nhìn vào tủ phân phối trong ảnh. Máy cắt, thanh cái và đầu cáp nằm gần nhau. Nếu cách điện suy giảm, dòng điện có thể phóng qua khe hở giữa hai phần dẫn điện. Đó là hồ quang. Chớp sáng đi kèm nhiệt mạnh, có thể gây bỏng, phá hỏng thiết bị và làm mất điện cả nhánh tải.",
    "Vậy cần theo dõi gì? Nhóm em quan sát chớp sáng ở khoang tủ và kiểm tra dòng điện trên nhánh tương ứng ngay lúc đó.",
)

assert hashlib.sha256(deck.read_bytes()).hexdigest() == expected
with NamedTemporaryFile(dir="tmp/interview", suffix=".pptx", delete=False) as file:
    staged = Path(file.name)
try:
    with ZipFile(deck) as original, ZipFile(staged, "w") as revised:
        old_notes = original.read(part).decode("utf-8")
        old_paragraph = re.search(
            r'<a:p xmlns:a="[^"]+"><a:r><a:t>Đây là ảnh một tủ phân phối hạ thế\..*?</a:t></a:r></a:p>',
            old_notes,
        )
        assert old_paragraph
        template = re.sub(r"<a:t>.*?</a:t>", "<a:t>{}</a:t>", old_paragraph.group())
        new_paragraphs = (paragraphs[0], "", paragraphs[1])
        new_notes = old_notes.replace(
            old_paragraph.group(), "".join(template.format(escape(p)) for p in new_paragraphs), 1
        )
        for item in original.infolist():
            revised.writestr(item, new_notes.encode("utf-8") if item.filename == part else original.read(item))

    with ZipFile(deck) as original, ZipFile(staged) as revised:
        assert revised.testzip() is None
        assert original.namelist() == revised.namelist()
        assert [name for name in original.namelist() if original.read(name) != revised.read(name)] == [part]
        values = [node.text for node in ElementTree.fromstring(revised.read(part)).findall(".//{*}t")]
        assert values[2:5] == [paragraphs[0], None, paragraphs[1]]
        assert values[0] == "00:25 – 01:00   |   35 giây"
        assert values[-1].startswith("Nguồn –")
        staged_hash = hashlib.sha256(staged.read_bytes()).hexdigest()
    assert hashlib.sha256(deck.read_bytes()).hexdigest() == expected
    os.replace(staged, deck)
    assert hashlib.sha256(deck.read_bytes()).hexdigest() == staged_hash
    print(deck, values[0], *paragraphs, sep="\n")
finally:
    staged.unlink(missing_ok=True)
