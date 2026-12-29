from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_slide23_matrix_checked.pptx")
original_hash = "2c23e6bc8ea987b9250d3af182d8dc909af0a8ccb101c5f6e759e9bad245975e"
slide_part = "ppt/slides/slide23.xml"
notes_part = "ppt/notesSlides/notesSlide23.xml"
matrix = (
    ("Cấu hình tải", "Không chớp", "Chớp nhẹ", "Chớp vừa", "Chớp mạnh"),
    ("1 tải", "Mức 0", "Mức 0", "Mức 1", "Mức 1"),
    ("2 tải song song", "Mức 0", "Mức 0", "Mức 1", "Mức 1"),
    ("3 tải song song", "Mức 1", "Mức 1", "Mức 2", "Mức 2"),
)
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}

def fill(paragraph, text, size=None):
    runs = paragraph.findall("a:r", ns)
    first = runs[0]
    first.find("a:t", ns).text = text
    for run in runs[1:]:
        paragraph.remove(run)
    style = first.find("a:rPr", ns)
    if style is not None and size is not None:
        style.set("sz", str(size))

def check():
    with ZipFile(source) as old, ZipFile(draft) as new:
        assert new.testzip() is None
        assert old.namelist() == new.namelist()
        assert {n for n in old.namelist() if old.read(n) != new.read(n)} == {slide_part, notes_part}
        doc = etree.fromstring(new.read(slide_part))
        actual = tuple(tuple(cell.find(".//a:t", ns).text for cell in row.findall("a:tc", ns))
                       for row in doc.findall(".//a:tbl/a:tr", ns))
        assert actual == matrix

assert sha256(source.read_bytes()).hexdigest() == original_hash, "PowerPoint file changed"
if argv[1:] == ["--save"]:
    check()
    source.write_bytes(draft.read_bytes())
    assert source.read_bytes() == draft.read_bytes()
    print("Slide 23 saved with 12 verified cases.")
else:
    with ZipFile(source) as old:
        slide = etree.fromstring(old.read(slide_part))
        shapes = slide.findall(".//p:sp", ns)
        title, intro = (shape.find("p:txBody", ns) for shape in shapes[1:3])
        fill(title.find("a:p", ns), "Kiểm thử phối hợp · 12 trường hợp")
        first, second = intro.findall("a:p", ns)
        fill(first, "Ngưỡng dòng · 1–2 tải dưới ngưỡng, 3 tải song song đạt ngưỡng.", 1750)
        fill(second, "Ngưỡng quang · Không chớp hoặc chớp nhẹ dưới ngưỡng, chớp vừa hoặc mạnh đạt ngưỡng.", 1750)
        extra = deepcopy(second)
        fill(extra, "Mỗi ô là một trường hợp thử. Đối chiếu mức Node báo với bảng.", 1750)
        intro.append(extra)
        shapes[2].find(".//a:xfrm/a:ext", ns).attrib.update({"cx": "11144250", "cy": "1130000"})
        frame = slide.find(".//p:graphicFrame/p:xfrm", ns)
        frame.find("a:off", ns).attrib.update({"x": "523875", "y": "2676525"})
        frame.find("a:ext", ns).attrib.update({"cx": "11144250", "cy": "3048000"})
        table = slide.find(".//a:tbl", ns)
        grid = table.find("a:tblGrid", ns)
        cols = grid.findall("a:gridCol", ns)
        for _ in range(3):
            grid.append(deepcopy(cols[1]))
        for col, width in zip(grid, (2743200, 2100262, 2100262, 2100263, 2100263), strict=True):
            col.set("w", str(width))
        for i, (row, values) in enumerate(zip(table.findall("a:tr", ns), matrix, strict=True)):
            row.set("h", "762000")
            left, right = row.findall("a:tc", ns)
            for _ in range(3):
                row.append(deepcopy(right))
            for j, (cell, value) in enumerate(zip(row.findall("a:tc", ns), values, strict=True)):
                p = cell.find("a:txBody/a:p", ns)
                fill(p, value, 1700)
                props = p.find("a:pPr", ns)
                if props is None:
                    props = etree.Element(f"{{{ns['a']}}}pPr")
                    p.insert(0, props)
                props.set("algn", "l" if j == 0 else "ctr")
                style = p.find("a:r/a:rPr", ns)
                if style is not None:
                    style.set("b", "1")
        notes = etree.fromstring(old.read(notes_part))
        for paragraph, value in zip(notes.xpath(".//a:p[a:r/a:t]", namespaces=ns), (
            "Bảng này ghép ba cấu hình tải với bốn trạng thái quang. Mỗi ô là một trường hợp, tổng cộng mười hai trường hợp.",
            "Ở hai hàng đầu, dòng dưới ngưỡng, nên chớp vừa hoặc mạnh chỉ cho mức 1. Ở hàng ba tải, dòng đã đạt ngưỡng, nên không chớp hoặc chớp nhẹ cho mức 1, còn chớp vừa hoặc mạnh cho mức 2.",
            "Em ghi mức Node báo sau mỗi lượt và đối chiếu với mức mong đợi trong bảng. Nguồn – Kế hoạch kiểm thử ArcMonitor.md, mục 3, bảng 3.",
        ), strict=True):
            fill(paragraph, value)
        changes = {slide_part: etree.tostring(slide), notes_part: etree.tostring(notes)}
        with ZipFile(draft, "w") as checked:
            for item in old.infolist():
                checked.writestr(item, changes[item.filename] if item.filename in changes else old.read(item))
    check()
