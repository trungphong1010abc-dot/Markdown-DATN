from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_component_notes_checked.pptx")
expected = "c5a59e2e5d0d3bc3787a1a916d48b84f058303d1ddafcad642c3f8488b855154"
data = json.loads(Path("tmp/interview/vietsol_component_notes.json").read_text(encoding="utf-8"))
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
entries = {f"ppt/notesSlides/notesSlide{i}.xml": values for i, values in data.items()}

def body(xml):
    root = etree.fromstring(xml)
    shape, = root.xpath(".//p:sp[p:nvSpPr/p:nvPr/p:ph/@type='body']", namespaces=ns)
    return root, shape.find("p:txBody", ns)

def texts(node):
    return ["".join(p.xpath(".//a:t/text()", namespaces=ns)) for p in node.findall("a:p", ns)]

def verify():
    with ZipFile(source) as before, ZipFile(draft) as after:
        assert after.testzip() is None and before.namelist() == after.namelist()
        assert {k for k in before.namelist() if before.read(k) != after.read(k)} == set(entries)
        for k, values in entries.items():
            original = texts(body(before.read(k))[1])
            revised = texts(body(after.read(k))[1])
            assert revised == [original[0], "NHÌN NHANH · " + values[0], "", *values[1:]]

assert sha256(source.read_bytes()).hexdigest() == expected, "PowerPoint file changed"
if argv[1:] == ["--save"]:
    verify()
    payload = draft.read_bytes()
    source.write_bytes(payload)
    assert source.read_bytes() == payload
    print("Saved and verified only the notes of slides 11–15.")
else:
    with ZipFile(source) as before, ZipFile(draft, "w") as after:
        for part in before.infolist():
            xml = before.read(part)
            if part.filename in entries:
                root, note = body(xml)
                timing = texts(note)[0]
                first = note.find(".//a:r/a:rPr", ns)
                style = deepcopy(first)
                for paragraph in note.findall("a:p", ns):
                    note.remove(paragraph)
                cue, *lines = entries[part.filename]
                for i, value in enumerate([timing, "NHÌN NHANH · " + cue, "", *lines]):
                    p = etree.SubElement(note, f"{{{ns['a']}}}p")
                    run = etree.SubElement(p, f"{{{ns['a']}}}r")
                    if style is not None:
                        props = deepcopy(style)
                        props.set("b", "1" if i < 2 else "0")
                        props.attrib.pop("err", None)
                        run.append(props)
                    etree.SubElement(run, f"{{{ns['a']}}}t").text = value
                xml = etree.tostring(root)
            after.writestr(part, xml)
    verify()
    print("Checked five revised notes and unchanged slide contents.")
