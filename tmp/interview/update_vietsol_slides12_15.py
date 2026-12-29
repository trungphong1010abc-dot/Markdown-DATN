from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile
from lxml import etree

source = Path("C:/Users/Lenovo/Desktop/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx")
draft = Path("tmp/interview/Vietsol_slides12_15_checked.pptx")
original_hash = "42de4d2c11f4af576543bbafa57499e009a619ea047fb506a379ef7f77bf40a2"
ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
slides = {
    12: (
        181, ("PA0 đo dòng · PA1 đo quang",
              "Hai ADC đọc cùng lúc để đối chiếu dòng điện và ánh sáng tại cùng một thời điểm.",
              "Timer → ADC → DMA",
              "Timer ra lệnh lấy mẫu, ADC đổi điện áp thành số, DMA chuyển kết quả vào bộ nhớ.",
              "VDD · VDDA · H1",
              "VDD cấp nguồn cho phần số. VDDA cấp nguồn cho ADC và có tụ lọc riêng. H1 nối ST-Link để nạp và gỡ lỗi."),
        ("PA0 và PA1 là hai đầu vào đo. Hai ADC lấy mẫu cùng lúc để em đối chiếu dòng điện và ánh sáng tại cùng một thời điểm.",
         "Timer tạo nhịp lấy mẫu. ADC đổi điện áp thành số. DMA tự chuyển mỗi mẫu vào bộ nhớ.",
         "VDD cấp nguồn cho phần số. VDDA có tụ lọc riêng để giảm nhiễu khi đo. Đầu H1 nối với ST-Link để nạp và gỡ lỗi."),
    ),
    13: (
        195, ("CT → R2",
              "CT tạo dòng thứ cấp nhỏ hơn. Điện trở gánh R2 biến dòng này thành điện áp.",
              "R4, R5 → U3B",
              "Tạo và giữ ổn định mức nền 1,65 V để ADC đọc được cả hai nửa chu kỳ.",
              "U3A → R3, C12 → PA0",
              "U3A đệm điện áp để khâu lọc và ADC ít ảnh hưởng đến tín hiệu trên R2. R3–C12 giảm nhiễu cao tần trước khi STM32 đọc."),
        ("Em đi từ đầu nối CT. Dòng thứ cấp chạy qua R2 và tạo ra điện áp trên điện trở gánh.",
         "R4 và R5 chia đôi nguồn. U3B giữ ổn định mức nền 1,65 V. Tín hiệu xoay chiều dao động quanh mức nền để ADC đọc được cả hai nửa chu kỳ.",
         "U3A đệm tín hiệu. R3 và C12 lọc nhiễu cao tần trước khi tín hiệu đi vào PA0."),
    ),
    14: (
        209, ("D1 thu ánh sáng",
              "Ánh sáng chiếu vào photodiode tạo ra dòng quang.",
              "U4A + R6 + C15 chuyển dòng thành áp",
              "Đây là mạch TIA. R6 quyết định điện áp thay đổi bao nhiêu khi dòng quang tăng. C15 giúp mạch ổn định.",
              "Hai tầng RC → PA1",
              "Giảm các đỉnh nhiễu có thể bị nhầm với xung sáng. Đo cùng một xung trước và sau lọc để xem xung thay đổi thế nào."),
        ("Khi có ánh sáng, photodiode D1 tạo ra dòng quang.",
         "U4A dùng hồi tiếp qua R6 để chuyển dòng quang thành điện áp. C15 giúp mạch ổn định.",
         "Tín hiệu qua hai tầng RC để giảm nhiễu trước khi đến PA1. Em sẽ đo cùng một xung tại đầu ra U4A và tại PA1 để xem bộ lọc ảnh hưởng đến xung thế nào."),
    ),
    15: (
        223, ("PB0 chọn chiều truyền",
              "Mức 1 để phát, mức 0 để nhận. R7 kéo PB0 xuống để Node mặc định ở chế độ nhận khi khởi động.",
              "Cờ TC báo đã phát xong",
              "STM32 đợi bit cuối ra khỏi UART rồi mới chuyển MAX3485 về nhận, tránh cắt mất đuôi bản tin.",
              "R8, R10 giữ mức chờ · R9 giảm phản xạ",
              "R8 kéo A lên, R10 kéo B xuống khi cả hai đầu ngừng phát. R9 mắc giữa A và B để giảm tín hiệu dội lại trên cáp."),
        ("Node và Gateway dùng chung cặp dây A và B nên thay phiên nhau phát. PB0 chọn chiều truyền. R7 giữ Node ở chế độ nhận lúc khởi động.",
         "Khi gửi xong, em đợi cờ TC báo bit cuối đã ra khỏi UART rồi mới chuyển về nhận. Nhờ vậy bản tin được gửi trọn vẹn.",
         "Khi cả hai đầu ngừng phát, R8 và R10 giữ mức chờ. R9 mắc giữa A và B để giảm phản xạ tín hiệu."),
    ),
}
parts = {f"ppt/{folder}/{prefix}{number}.xml"
         for number in slides for folder, prefix in (("slides", "slide"), ("notesSlides", "notesSlide"))}

def fill(paragraph, line, size=None):
    runs = paragraph.findall("a:r", ns)
    assert runs
    first = runs[0]
    for run in runs[1:]:
        paragraph.remove(run)
    first.find("a:t", ns).text = line
    props = first.find("a:rPr", ns)
    if props is not None:
        props.attrib.pop("err", None)
        if size:
            props.set("sz", str(size))

assert sha256(source.read_bytes()).hexdigest() == original_hash, "The source file changed"
if argv[1:] == ["--save"]:
    with ZipFile(source) as original, ZipFile(draft) as checked:
        assert original.namelist() == checked.namelist()
        assert {name for name in original.namelist() if original.read(name) != checked.read(name)} == parts
        assert checked.testzip() is None
    source.write_bytes(draft.read_bytes())
    assert source.read_bytes() == draft.read_bytes()
    print("Saved and verified slides 12–15.")
else:
    with ZipFile(source) as original:
        edits = {}
        for number, (start, texts, notes) in slides.items():
            part = f"ppt/slides/slide{number}.xml"
            root = etree.fromstring(original.read(part))
            for i, value in enumerate(texts):
                shape, = root.xpath(f".//p:sp[p:nvSpPr/p:cNvPr/@id='{start+i}']", namespaces=ns)
                paragraph, = shape.findall("p:txBody/a:p", ns)
                fill(paragraph, value, 1725 if i % 2 else 1950)
            edits[part] = etree.tostring(root)
            part = f"ppt/notesSlides/notesSlide{number}.xml"
            root = etree.fromstring(original.read(part))
            existing = root.xpath(".//a:p[a:r/a:t]", namespaces=ns)
            if len(existing) == 2:
                existing[-1].addnext(deepcopy(existing[-1]))
                existing = root.xpath(".//a:p[a:r/a:t]", namespaces=ns)
            for paragraph, value in zip(existing, notes, strict=True):
                fill(paragraph, value)
            edits[part] = etree.tostring(root)
        with ZipFile(draft, "w") as checked:
            for info in original.infolist():
                checked.writestr(info, edits.get(info.filename, original.read(info)))
    print(draft)
