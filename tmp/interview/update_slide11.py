from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_slide11_checked.pptx")
original_hash = "f7cc2fb6141c3af79067869387a6cce76f8999abc9f1020b3d4bbb36cc2776ed"
part = "ppt/slides/slide11.xml"
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}

if argv[1:] == ["--save"]:
    assert sha256(source.read_bytes()).hexdigest() == original_hash, "PowerPoint file changed"
    with ZipFile(source) as before, ZipFile(draft) as after:
        assert [name for name in before.namelist() if before.read(name) != after.read(name)] == [part]
        assert after.testzip() is None
    source.write_bytes(draft.read_bytes())
    assert sha256(source.read_bytes()).digest() == sha256(draft.read_bytes()).digest()
    print(f"Saved slide 11 in {source}")
else:
    assert sha256(source.read_bytes()).hexdigest() == original_hash
    edits = {
        "167": (150, 47, ["LD1117S33TR"]),
        "168": (200, 84, ["Vᵢₙ = 5 V, Vₒᵤₜ = 3,3 V", "Iₒᵤₜ dự toán = 115,4 mA = 0,1154 A"]),
        "169": (284, 47, ["1. Công suất tỏa nhiệt"]),
        "170": (334, 82, ["P = (Vᵢₙ − Vₒᵤₜ) × Iₒᵤₜ", "P = (5 − 3,3) × 0,1154 ≈ 0,196 W"]),
        "171": (420, 47, ["2. Nhiệt độ mối nối ước tính"]),
        "172": (471, 190, [
            "Ta = 30 °C, RθJA = 110 °C/W",
            "ΔT = P × RθJA ≈ 0,196 × 110 = 21,6 °C",
            "Tj = Ta + ΔT ≈ 30 + 21,6 = 51,6 °C",
            "Kết luận · 51,6 °C < 125 °C",
        ]),
    }
    with ZipFile(source) as before:
        slide = etree.fromstring(before.read(part))
        for shape_id, (top, height, lines) in edits.items():
            shape, = slide.xpath(f".//p:sp[p:nvSpPr/p:cNvPr/@id='{shape_id}']", namespaces=ns)
            shape.find(".//a:xfrm/a:off", ns).set("y", str(top * 9525))
            shape.find(".//a:xfrm/a:ext", ns).set("cy", str(height * 9525))
            body = shape.find("p:txBody", ns)
            prototype = body.find("a:p", ns)
            run_style = deepcopy(prototype.find("a:r/a:rPr", ns))
            run_style.attrib.pop("err", None)
            for paragraph in body.findall("a:p", ns):
                body.remove(paragraph)
            for line in lines:
                p = etree.SubElement(body, f"{{{ns['a']}}}p")
                if prototype.find("a:pPr", ns) is not None:
                    p.append(deepcopy(prototype.find("a:pPr", ns)))
                run = etree.SubElement(p, f"{{{ns['a']}}}r")
                run.append(deepcopy(run_style))
                etree.SubElement(run, f"{{{ns['a']}}}t").text = line
        with ZipFile(draft, "w") as after:
            for info in before.infolist():
                after.writestr(info, etree.tostring(slide) if info.filename == part else before.read(info))
    with ZipFile(draft) as after:
        assert after.testzip() is None
        print("\n".join(etree.fromstring(after.read(part)).xpath(".//a:t/text()", namespaces=ns)))
