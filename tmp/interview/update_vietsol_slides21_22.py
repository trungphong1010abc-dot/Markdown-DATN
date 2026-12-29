from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_slides21_22_checked.pptx")
original_hash = "a6652efbc101b83a6fb080d16237501a5c99fd709f06d66983b760d849645b83"
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
texts = {
    21: {
        305: "Kênh dòng · Thử lần lượt 1, 2 và 3 tải",
        306: "Ghi giá trị dòng STM32 đọc được ở mỗi mức tải. Kiểm tra xem giá trị đo có tăng khi thêm tải không.",
        319: "Kênh quang · Trước và khi có chớp",
        320: "Đọc mã ADC tại PA1 khi chưa có chớp để lấy mức nền.",
        321: "Khi có chớp, ghi mã ADC cao nhất tại PA1 và xem nó tăng bao nhiêu so với nền.",
        322: "Dùng kết quả đo riêng từng kênh để chọn ngưỡng trước khi thử kết hợp.",
    },
    22: {
        329: "Tìm lỗi khi số đo kênh quang sai",
        331: "1. Đo điện áp tại PA1",
        332: "Giữ ánh sáng ổn định và dùng đồng hồ vạn năng đo điện áp tại chân PA1.",
        333: "2. Đọc mã ADC từ STM32",
        334: "So mã ADC với điện áp đã đo. Nếu lệch, kiểm tra nguồn VDDA và cấu hình ADC.",
        335: "3. Kiểm tra dữ liệu gửi đi",
        336: "Nếu mã ADC đúng, so dữ liệu Node gửi, Gateway nhận và máy tính hiển thị.",
    },
}
notes = {
    21: (
        "Bước 2 – Đo riêng từng kênh",
        "Với kênh dòng, em thử lần lượt một, hai và ba tải. Em ghi giá trị dòng STM32 đọc được và xem giá trị đó có tăng khi thêm tải không.",
        "Với kênh quang, em đọc mã ADC tại PA1 khi chưa có chớp để lấy mức nền. Khi có chớp, em ghi mã cao nhất rồi so với nền. Em dùng kết quả đo riêng để chọn ngưỡng trước khi thử kết hợp.",
    ),
    22: (
        "Bước 3 – Tìm lỗi khi số đo kênh quang sai",
        "Nếu dữ liệu quang trên máy tính bị sai, em giữ ánh sáng ổn định rồi dùng đồng hồ vạn năng đo điện áp tại PA1. Sau đó em đọc mã ADC từ STM32 và đối chiếu với điện áp vừa đo.",
        "Nếu hai giá trị lệch nhau, em kiểm tra nguồn VDDA và cấu hình ADC. Nếu mã ADC đúng, em so dữ liệu gửi từ Node, dữ liệu Gateway nhận và giá trị máy tính hiển thị để tìm điểm bắt đầu sai.",
    ),
}
parts = {f"ppt/{folder}/{prefix}{i}.xml" for i in texts
         for folder, prefix in (("slides", "slide"), ("notesSlides", "notesSlide"))}

def fill(paragraph, value):
    runs = paragraph.findall("a:r", ns)
    runs[0].find("a:t", ns).text = value
    for run in runs[1:]:
        paragraph.remove(run)

def verify():
    with ZipFile(source) as old, ZipFile(draft) as new:
        assert new.testzip() is None and new.namelist() == old.namelist()
        assert {p for p in old.namelist() if old.read(p) != new.read(p)} == parts
        for i, values in texts.items():
            doc = etree.fromstring(new.read(f"ppt/slides/slide{i}.xml"))
            for key, value in values.items():
                assert doc.xpath(f".//p:sp[p:nvSpPr/p:cNvPr/@id='{key}']//a:t/text()", namespaces=ns) == [value]
            doc = etree.fromstring(new.read(f"ppt/notesSlides/notesSlide{i}.xml"))
            assert doc.xpath(".//a:t/text()", namespaces=ns)[:3] == list(notes[i])

assert sha256(source.read_bytes()).hexdigest() == original_hash, "PowerPoint file changed"
if argv[1:] == ["--save"]:
    verify()
    payload = draft.read_bytes()
    source.write_bytes(payload)
    assert source.read_bytes() == payload
    print("Saved slides 21 and 22.")
else:
    with ZipFile(source) as old:
        edited = {}
        for i, replacements in texts.items():
            path = f"ppt/slides/slide{i}.xml"
            doc = etree.fromstring(old.read(path))
            for id, value in replacements.items():
                p, = doc.xpath(f".//p:sp[p:nvSpPr/p:cNvPr/@id='{id}']/p:txBody/a:p", namespaces=ns)
                fill(p, value)
            edited[path] = etree.tostring(doc)
            path = f"ppt/notesSlides/notesSlide{i}.xml"
            doc = etree.fromstring(old.read(path))
            for p, value in zip(doc.xpath(".//a:p[a:r/a:t]", namespaces=ns), notes[i]):
                fill(p, value)
            edited[path] = etree.tostring(doc)
        with ZipFile(draft, "w") as new:
            for item in old.infolist():
                new.writestr(item, edited[item.filename] if item.filename in edited else old.read(item))
    verify()
    print("Verified slide text and notes.")
