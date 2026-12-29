from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_slide23_table_repaired.pptx")
part = "ppt/slides/slide23.xml"
expected_hash = "4cf62d2f9afcdeea973201abd3d5a9f80ba9f4618d3680cd329feb81c77e600d"
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
expected = [
    ["Cấu hình tải", "Không chớp", "Chớp nhẹ", "Chớp vừa", "Chớp mạnh"],
    ["1 tải", "Mức 0", "Mức 0", "Mức 1", "Mức 1"],
    ["2 tải song song", "Mức 0", "Mức 0", "Mức 1", "Mức 1"],
    ["3 tải song song", "Mức 1", "Mức 1", "Mức 2", "Mức 2"],
]

def verify():
    with ZipFile(source) as old, ZipFile(draft) as new:
        assert new.testzip() is None
        assert new.namelist() == old.namelist()
        assert [n for n in new.namelist() if new.read(n) != old.read(n)] == [part]
        root = etree.fromstring(new.read(part))
        rows = root.findall(".//a:tbl/a:tr", ns)
        cells = []
        for row in rows:
            assert [etree.QName(c).localname for c in row] == ["tc"] * 5 + ["extLst"]
            cells.append(["".join(cell.xpath(".//a:t/text()", namespaces=ns)) for cell in row[:-1]])
        assert cells == expected

assert sha256(source.read_bytes()).hexdigest() == expected_hash, "PowerPoint file changed"
if argv[1:] == ["--save"]:
    verify()
    content = draft.read_bytes()
    source.write_bytes(content)
    assert source.read_bytes() == content
    print("Repaired all table rows in slide 23 and saved the existing deck.")
else:
    with ZipFile(source) as old:
        root = etree.fromstring(old.read(part))
        for row in root.findall(".//a:tbl/a:tr", ns):
            extensions = row.find("a:extLst", ns)
            assert extensions is not None
            row.append(extensions)
        with ZipFile(draft, "w") as new:
            for entry in old.infolist():
                new.writestr(entry, etree.tostring(root) if entry.filename == part else old.read(entry))
    verify()
    print("Verified all five columns in schema order and all 12 outcomes.")
