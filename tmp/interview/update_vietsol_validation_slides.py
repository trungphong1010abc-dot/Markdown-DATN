from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_validation_checked.pptx")
original_hash = "32313f32744ff45546db9e86daa154f21a0e7827d450c22ebee9030cc7b47299"
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
texts = {
    17: {
        249: "Xử lý lỗi khoảng cách giữa hai pad STM32",
        251: "DRC báo lỗi khoảng cách",
        252: "Lần kiểm tra 25/11: hai pad U2-1 và U2-2 cách nhau 0,22 mm. Luật chung yêu cầu 0,254 mm.",
        253: "Kiểm tra footprint",
        254: "Đối chiếu kích thước pad với bản vẽ chân STM32.",
        255: "Đối chiếu khả năng gia công",
        256: "Kiểm tra khoảng hở nhà gia công chấp nhận, rà soát luật áp dụng rồi chạy lại DRC.",
    },
    20: {
        289: "Kiểm tra bo khi cấp nguồn lần đầu",
        290: "Bo chưa cấp nguồn",
        291: "Kiểm tra chiều linh kiện, cực tính tụ, mối hàn và chập nguồn.",
        292: "Cấp nguồn có giới hạn dòng",
        293: "Cấp 5 V, theo dõi dòng tiêu thụ và đo đầu ra 3,3 V tại U1.",
        294: "Kiểm tra đường đo",
        295: "Đo mức nền 1,65 V tại U3B và kiểm tra độ gợn nguồn.",
        297: "Dùng ST-Link qua SWD để kiểm tra STM32 và đọc thử ADC.",
    },
    21: {
        304: "Đo riêng từng kênh trước khi thử chung",
        305: "Kênh dòng · Thay đổi tải",
        306: "Quan sát điện áp trên R2 có tăng theo dòng tải và tín hiệu tại PA0 có bị cắt đỉnh không.",
        319: "Kênh quang · Quan sát xung",
        320: "Ghi mức nền tại PA1 trước khi đo xung.",
        321: "So sánh biên độ và độ rộng của cùng một xung tại đầu ra U4A và chân PA1.",
        322: "Ghi điều kiện thử, tín hiệu đo được và mức thay đổi so với nền.",
    },
    22: {
        329: "Tìm điểm dữ liệu bắt đầu sai",
        331: "Đo tại PA1",
        332: "Xác nhận điện áp thực tế ở đầu vào STM32.",
        333: "Đọc mẫu ADC thô",
        334: "Nếu mẫu lệch so với điện áp đo được, kiểm tra VDDA, kênh ADC và thời gian lấy mẫu.",
        335: "Đối chiếu bản tin",
        336: "Nếu mẫu thô đúng, kiểm tra thứ tự mẫu trong DMA rồi so dữ liệu tại Node, Gateway và máy tính.",
    },
    23: {
        354: "Thử kết hợp dòng điện và ánh sáng",
        355: "12 trường hợp: ghép 3 mức tải với 4 trạng thái quang gồm không chớp, chớp nhẹ, vừa và mạnh.",
    },
}
notes = {
    17: (
        "Trong một lần chạy DRC, Altium báo hai pad STM32 quá sát nhau so với luật chung.",
        "Em sẽ kiểm tra xem footprint có đúng kích thước chân IC không, rồi đối chiếu khoảng hở với khả năng gia công.",
        "Thu nhỏ đường mạch giúp dễ đi dây. Với lỗi khoảng hở giữa hai pad, em rà soát luật khoảng cách rồi chạy lại DRC.",
    ),
    20: (
        "Bước 1 – Đưa bo vào hoạt động lần đầu",
        "Em kiểm tra chiều linh kiện, mối hàn và chập nguồn trước. Khi cấp điện, em giới hạn dòng, theo dõi dòng tiêu thụ và đo đầu ra 3,3 V.",
        "Sau khi kiểm tra độ gợn nguồn và xác nhận mức nền 1,65 V, em mới nạp chương trình thử qua ST-Link để kiểm tra ADC.",
    ),
    21: (
        "Bước 2 – Kiểm thử riêng từng kênh",
        "Em thử từng kênh riêng để biết mỗi mạch phản ứng thế nào. Kênh dòng thì thay đổi tải, đo áp trên R2 và nhìn dạng sóng tại PA0.",
        "Kênh quang thì đo cùng một xung ở đầu ra TIA và ở PA1 để xem bộ lọc làm biên độ và độ rộng xung thay đổi bao nhiêu. Kết quả đo là cơ sở để chọn ngưỡng thử kết hợp.",
        "Nguồn – Chương 3 bảng 3.1 và mục 3.5.3.",
    ),
    22: (
        "Bước 3 – Khoanh vùng lỗi",
        "Nếu máy tính hiển thị sai, em lần theo ba điểm là chân PA1, mẫu ADC thô và bản tin. Em so kết quả ở từng điểm với tín hiệu đi vào khâu đó.",
        "Nếu mẫu thô sai so với điện áp tại PA1, em kiểm tra VDDA và cấu hình ADC. Nếu mẫu thô đúng, em kiểm tra thứ tự DMA và đối chiếu bản tin từ Node qua Gateway đến máy tính.",
        "Nguồn – Tình huống giả định phục vụ phỏng vấn. Chương 3 bảng 3.1 và mục 3.3.1.2.",
    ),
    23: (
        "Sau khi thử riêng, em ghép từng mức tải với từng trạng thái quang để có 12 trường hợp.",
        "Mức báo tương ứng với số kênh đạt ngưỡng. Không kênh nào đạt thì mức 0, một kênh thì mức 1, cả hai thì mức 2.",
        "Trong kế hoạch này, 3 tải đạt ngưỡng dòng và chớp vừa hoặc mạnh đạt ngưỡng quang. Em ghi mức Node báo ở từng lượt rồi đối chiếu với mức mong đợi.",
    ),
}
parts = {f"ppt/{folder}/{prefix}{number}.xml"
         for number in texts for folder, prefix in (("slides", "slide"), ("notesSlides", "notesSlide"))}

def fill(body, value, size=None):
    paragraphs = body.findall("a:p", ns)
    if paragraphs:
        p = paragraphs[0]
        for extra in paragraphs[1:]:
            body.remove(extra)
    else:
        p = body
    runs = p.findall("a:r", ns)
    assert runs
    retain = runs[0]
    for run in runs[1:]:
        p.remove(run)
    retain.find("a:t", ns).text = value
    style = retain.find("a:rPr", ns)
    if style is not None:
        style.attrib.pop("err", None)
        if size:
            style.set("sz", str(size))

def shape(root, id):
    item, = root.xpath(f".//p:sp[p:nvSpPr/p:cNvPr/@id='{id}']", namespaces=ns)
    return item

def place(item, top, height):
    item.find(".//a:xfrm/a:off", ns).set("y", str(top * 9525))
    item.find(".//a:xfrm/a:ext", ns).set("cy", str(height * 9525))

assert sha256(source.read_bytes()).hexdigest() == original_hash, "PowerPoint file changed"
if argv[1:] == ["--save"]:
    with ZipFile(source) as original, ZipFile(draft) as checked:
        assert original.namelist() == checked.namelist()
        assert {name for name in original.namelist() if original.read(name) != checked.read(name)} == parts
        assert checked.testzip() is None
    source.write_bytes(draft.read_bytes())
    assert source.read_bytes() == draft.read_bytes()
    print("Saved and verified slides 17 and 20–23.")
else:
    with ZipFile(source) as original:
        edits = {}
        for number, replacements in texts.items():
            part = f"ppt/slides/slide{number}.xml"
            root = etree.fromstring(original.read(part))
            for id, value in replacements.items():
                fill(shape(root, id).find("p:txBody", ns), value, 1900 if id in (292, 331) else None)
            if number == 21:
                for id in range(307, 319):
                    item = shape(root, id)
                    item.getparent().remove(item)
                fill(shape(root, 306).find("p:txBody", ns), replacements[306], 2175)
                place(shape(root, 306), 236, 143)
                place(shape(root, 320), 236, 90)
                place(shape(root, 321), 332, 135)
                place(shape(root, 322), 555, 88)
            if number == 23:
                table = root.find(".//a:tbl", ns)
                rows = [
                    ("Mức mong đợi", "Điều kiện đạt ngưỡng"),
                    ("Mức 0", "Cả hai kênh dưới ngưỡng."),
                    ("Mức 1", "Chỉ một kênh đạt ngưỡng."),
                    ("Mức 2", "Cả hai kênh đạt ngưỡng."),
                ]
                for row, values in zip(table.findall("a:tr", ns), rows, strict=True):
                    for cell, value in zip(row.findall("a:tc", ns), values, strict=True):
                        fill(cell.find("a:txBody", ns), value)
                place(shape(root, 355), 145, 103)
                body = shape(root, 355).find("p:txBody", ns)
                paragraph = deepcopy(body.find("a:p", ns))
                fill(paragraph, "Đối chiếu mức Node báo với mức mong đợi sau mỗi lượt thử.")
                body.append(paragraph)
                frame = root.find(".//p:graphicFrame/p:xfrm/a:off", ns)
                frame.set("y", str(267 * 9525))
            edits[part] = etree.tostring(root)
            part = f"ppt/notesSlides/notesSlide{number}.xml"
            root = etree.fromstring(original.read(part))
            paragraphs = root.xpath(".//a:p[a:r/a:t]", namespaces=ns)
            for paragraph, value in zip(paragraphs, notes[number]):
                fill(paragraph, value)
            edits[part] = etree.tostring(root)
        with ZipFile(draft, "w") as checked:
            for info in original.infolist():
                checked.writestr(info, edits[info.filename] if info.filename in edits else original.read(info))
    print(draft)
