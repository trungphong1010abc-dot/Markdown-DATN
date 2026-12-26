import fs from 'node:fs/promises'
import path from 'node:path'
import sharp from 'sharp'
import JSZip from 'jszip'
import {Presentation,PresentationFile} from '@oai/artifact-tool'
import {finalizePresentation} from 'file:///C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs'
process.env.RUNTIME_NODE_MODULES='C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
const root='tmp/interview'
const deck=Presentation.create({slideSize:{width:1280,height:720}})
const navy='#102D43',teal='#006D68',ink='#263F50',white='#FFFFFF',font='Arial'
const base='Báo cáo đồ án tốt nghiệp/hinh_chuong_'
const refs=['Báo cáo ĐATN demo.docx','Chương 2 Cơ sở lý thuyết.md','Chương 3 Thiết kế phần cứng.md']
const data=[]
function label(s,t,x,y,w,h,size,bold=false,color=ink,align='left'){
 const shape=s.shapes.add({geometry:'textbox',name:t.slice(0,35),position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}})
 shape.text=t
 shape.text.style={typeface:font,fontSize:size,bold,color,alignment:align,verticalAlignment:'middle',insets:{left:0,right:0,top:0,bottom:0},wrap:'square',autoFit:'none'}
}
function page(c,title,speech,src){
 const s=deck.slides.add()
 s.background.fill=white
 const note=speech+'\n\nNguồn – '+refs[c-1]+' · '+src
 s.speakerNotes.text=note
 data.push({title,note})
 if(title){
 label(s,['Chương 1   /   Tổng quan đề tài','Chương 2   /   Cơ sở lý thuyết','Chương 3   /   Thiết kế phần cứng'][c-1],55,20,1160,36,21,true,teal)
 label(s,title,54,62,1180,69,40,true,navy)
 }
 return s
}
async function pic(s,id,x,y,w,h,alt){
 let input
 if(id==='cab'){
 const z=await JSZip.loadAsync(await fs.readFile('D:/HUST/Tai_lieu_DH_Phong/Do_An/DATN/Báo cáo ĐATN demo.docx'))
 input=await z.file('word/media/image2.jpg').async('nodebuffer')
 }else{
 const dir=base+id[0]
 const file=(await fs.readdir(dir)).find(f=>f.startsWith(id+'_'))
 input=path.join(dir,file)
 }
 const img=sharp(input)
 const {width,height}=await img.metadata()
 const k=Math.min(w/width,h/height)
 const a=width*k,b=height*k
 const blob=await img.resize({width:1650,withoutEnlargement:true}).png().toBuffer()
 s.images.add({blob,contentType:'image/png',alt,fit:'contain',position:{left:x+(w-a)/2,top:y+(h-b)/2,width:a,height:b}})
}
function block(s,x,y,w,h,head,body){
 label(s,head,x,y,w,52,29,true,teal)
 label(s,body,x,y+50,w,Math.min(100,h-50),25,false,ink)
}
async function split(s,id,alt,items,wide=640,right=false){
 const tx=right?55:wide+86
 const tw=1166-wide-30
 await pic(s,id,right?1225-wide:55,148,wide,524,alt)
 const space=504/items.length
 items.forEach(([h,v],i)=>block(s,tx,150+i*space,tw,space-9,h,v))
}
async function pair(s,items,foot=''){
 for(const [i,[id,alt,h,v]] of items.entries()){
 const x=55+i*600
 await pic(s,id,x,144,565,288,alt)
 label(s,h,x,447,565,48,29,true,teal,'center')
 label(s,v,x,504,565,93,25,false,ink,'center')
 }
 if(foot)label(s,foot,55,614,1170,70,25,true,navy,'center')
}
let s=page(1,'','Em chào thầy cô. Em là Nguyễn Trung Phong. Em xin trình bày phần tổng quan, cơ sở lý thuyết và thiết kế phần cứng của đồ án phát hiện chớp hồ quang điện. Em sẽ bắt đầu từ hiện tượng trong tủ điện, rồi giới thiệu cách nhóm em đưa hai tín hiệu dòng điện và ánh sáng về cùng một bo đo.','Trang bìa và danh sách sinh viên. Tên đề tài theo README.md. Mô hình bo theo hình 3.23 của Chương 3.')
s.background.fill=navy
label(s,'ĐẠI HỌC BÁCH KHOA HÀ NỘI',55,40,1150,46,24,true,white)
label(s,'ĐỒ ÁN TỐT NGHIỆP',55,128,655,40,23,true,'#7CE1CF')
label(s,'Thiết kế hệ thống nhúng IoT\nphát hiện chớp hồ quang điện',52,186,740,146,46,true,white)
label(s,'Trong hệ thống điện hạ thế và trung thế\ntrong công nghiệp',55,351,675,90,29,false,white)
label(s,'Nguyễn Trung Phong  ·  Lương Thị Ngọc Hà',55,545,740,50,27,true,white)
label(s,'EE2  ·  K67',55,602,710,45,24,false,'#7CE1CF')
await pic(s,'3_23',804,165,427,389,'Mô hình 3D bo Node trên Altium Designer')
s=page(1,'Chớp hồ quang điện trong tủ phân phối','Trong tủ điện, nếu cách điện suy giảm, dòng điện có thể phóng qua khe hở giữa hai phần dẫn điện. Hồ quang phát ra ánh sáng rất mạnh và tỏa nhiệt. Ở ảnh này, các đầu nối và thiết bị đóng cắt nằm gần nhau. Một sự cố tại đây có thể làm hỏng thiết bị và gián đoạn cấp điện cho các nhánh phía sau. Chớp sáng là dấu hiệu đầu tiên nhóm em quan tâm.','Mục 1.1, 1.2 và hình 1.1. Ảnh minh họa tủ phân phối.')
await split(s,'cab','Tủ phân phối hạ thế trong hình 1.1',[['Hiện tượng','Dòng điện phóng qua khe hở giữa các phần dẫn điện, tạo ra ánh sáng mạnh và nhiệt.'],['Hậu quả','Nhiệt có thể gây bỏng, làm hỏng thiết bị và gián đoạn cấp điện.']],595)
s=page(1,'Vì sao cần đo cả ánh sáng và dòng điện?','Giả sử kỹ thuật viên mở cửa tủ và chiếu đèn vào bên trong. Cảm biến quang có thể thấy ánh sáng tăng đột ngột. Tương tự, khi đóng thêm tải, dòng trên nhánh có thể tăng. Vì thế, nhóm em muốn biết hai dấu hiệu có xuất hiện cùng lúc hay không. Mục tiêu của nguyên mẫu là ghi nhận và cảnh báo sự kiện nghi ngờ trên mô hình trong phòng thí nghiệm.','Mục 1.1, 1.6 và 1.7. Nguyên tắc phối hợp theo Chương 2 mục 2.1.')
label(s,'Ánh sáng tăng đột ngột',55,195,565,76,35,true,teal)
label(s,'Đèn thao tác cũng có thể tạo ra một xung sáng trong tủ.',55,281,535,115,29)
label(s,'Dòng điện vượt ngưỡng',656,195,570,76,35,true,teal)
label(s,'Dòng điện có thể tăng khi đóng thêm tải trên nhánh.',656,281,535,115,29)
label(s,'Mục tiêu của nguyên mẫu',55,473,1160,62,30,true,navy)
label(s,'Cảnh báo khi ánh sáng tăng đột ngột và dòng điện vượt ngưỡng trong cùng khoảng thời gian.',55,548,1130,108,30)
s=page(2,'Cảm biến quang 1S30 và mô-đun bảo vệ 1S23','Nhóm em tham khảo hệ thống của Mors Smitt. Cảm biến điểm 1S30 đặt trong khoang cần giám sát. Khi có chớp sáng, nó chuyển ánh sáng thành tín hiệu điện gửi về 1S23. Mô-đun này so sánh tín hiệu với ngưỡng cài đặt rồi gửi xung tới rơ-le. Thời gian dưới hai mili giây là thông số riêng của mô-đun công nghiệp.','Mục 2.1.1, hình 2.1 và bảng 2.1.')
await split(s,'2_01','Mô-đun 1S23 và cảm biến 1S30 của Mors Smitt',[['Cảm biến điểm 1S30','Ghi nhận chớp sáng trong khoang tủ và gửi tín hiệu điện về mô-đun.'],['Mô-đun 1S23','Nhận tín hiệu từ một hoặc hai cảm biến. Khi vượt ngưỡng, mô-đun gửi xung đến rơ-le bảo vệ.'],['Thời gian tác động','Dưới 2 ms theo thông số của 1S23.']],460)
s=page(2,'Biến dòng công nghiệp phục vụ đo lường và bảo vệ','Biến dòng, hay CT, biến đổi dòng xoay chiều lớn ở mạch động lực thành dòng nhỏ hơn ở thứ cấp. Với loại đo lường, điều quan trọng là độ chính xác khi tải vận hành bình thường. Với loại bảo vệ, rơ-le còn cần tín hiệu khi dòng tăng cao trong sự cố. Ví dụ, biến dòng TRP80 có tỷ số danh định 1200 trên 5 ampe.','Mục 2.1.2, hình 2.2 và 2.3.')
await pair(s,[['2_02','AcuCT S125','CT đo lường AcuCT S125','Cấp chính xác 0,2. Cấp tín hiệu cho đồng hồ trong dải dòng vận hành.'],['2_03','Circutor TRP80','CT bảo vệ TRP80','Tỷ số 1200/5 A, cấp 5P20. Cấp tín hiệu cho rơ-le khi có dòng sự cố.']],'Dòng thứ cấp định mức thường gặp trong công nghiệp là 1 A hoặc 5 A.')
s=page(2,'Phối hợp quang và dòng ở một nhánh tủ điện','Ở sơ đồ này, hai điểm đỏ là vị trí đặt cảm biến quang tại khoang biến dòng và khoang đầu cáp. Cả hai cùng nối về mô-đun 1S23. Rơ-le nhận tín hiệu từ mô-đun và nhận dòng từ CT của nhánh. Khi đủ điều kiện bảo vệ, rơ-le điều khiển máy cắt phía trên để cô lập nhánh đó. Nhóm em vận dụng cách phối hợp hai tín hiệu vào nguyên mẫu cảnh báo.','Mục 2.1.3.1, hình 2.7.')
await split(s,'2_07','Sơ đồ bảo vệ khoang đầu cáp và biến dòng',[['Hai điểm thu ánh sáng','Cảm biến 1S30 đặt ở khoang CT và khoang đầu cáp, cùng nối về 1S23.'],['Rơ-le nhận hai tín hiệu','Mô-đun 1S23 báo chớp sáng. CT cung cấp tín hiệu dòng của nhánh.'],['Cô lập nhánh sự cố','Rơ-le ra lệnh mở máy cắt khi đủ điều kiện bảo vệ.']],500)
s=page(2,'Node xử lý tại chỗ, Gateway chuyển dữ liệu','Trong mô hình thử nghiệm, một Node nối trực tiếp với một Gateway. Cặp dây xoắn A và B giúp hai dây chịu nhiễu gần giống nhau. Bộ thu lấy hiệu điện áp giữa chúng nên giảm được ảnh hưởng của nhiễu chung. Gateway chuyển dữ liệu qua USB để ghi tại máy tính. Với giám sát từ xa, Gateway gửi bản tin MQTT đến máy chủ trung gian để chuyển tới giao diện đã đăng ký.','Mục 2.2.1, 2.2.2.3, 2.2.3.4 và hình 2.13. Hình minh họa cáp Belden 9841.')
await split(s,'2_13','Cặp dây xoắn trong cáp RS-485 minh họa',[['Node','Lấy mẫu hai kênh và xử lý ngay tại điểm đo.'],['RS-485 điểm đến điểm','Bộ thu đọc hiệu điện áp A − B để giảm ảnh hưởng của nhiễu chung.'],['Gateway','Chuyển dữ liệu qua USB để lưu tại máy tính và qua MQTT để giám sát từ xa.']],420,true)
s=page(2,'Hai cảm biến của nguyên mẫu','Với mô hình trong phòng thí nghiệm, nhóm chọn biến dòng mini có đầu ra ở mức miliampe. Một lượt dây tải qua lõi đóng vai trò cuộn sơ cấp. Dòng thứ cấp bằng một phần nghìn dòng sơ cấp. Ở kênh quang, photodiode tạo dòng nhỏ khi nhận ánh sáng. Hai cảm biến đều cho tín hiệu dòng nên cần mạch chuyển sang điện áp để STM32 đọc được.','Mục 2.3.1, 2.3.2, hình 2.21 và 2.23. Tỷ số CT theo cấu hình đã chốt.')
await pair(s,[['2_21','CT mini DL-CT08CL6-1000/1','DL-CT08CL6-1000/1','Với một lượt dây qua lõi, dòng thứ cấp bằng dòng sơ cấp chia cho 1000.'],['2_23','Photodiode BPW 34 S-Z','BPW 34 S-Z','Photodiode chuyển ánh sáng thành dòng quang. Vùng nhạy sáng rộng 7,02 mm².']],'Hai kênh đều cần chuyển dòng điện thành điện áp trước khi đưa vào ADC.')
s=page(2,'Linh kiện xử lý tín hiệu trên Node','MCP6002 có hai bộ khuếch đại thuật toán và làm việc được với nguồn đơn 3,3 vôn. Nhóm dùng các bộ khuếch đại này để đệm điện áp ở kênh dòng và chuyển dòng quang thành điện áp. STM32 có hai bộ ADC, phù hợp để lấy mẫu hai kênh cùng lúc. MAX3485 đảm nhiệm phần giao tiếp với đường dây RS-485.','Mục 2.3.3 đến 2.3.5, hình 2.25, 2.28 và 2.29. Hình MCP6002 minh họa sơ đồ chân, bo dùng vỏ SOIC-8 theo bảng 3.5 và 3.6.')
for(const [i,[id,h,v]] of [['2_25','MCP6002','Đệm điện áp kênh dòng và chuyển dòng quang thành điện áp.'],['2_28','STM32F103C8T6','Hai ADC 12 bit lấy mẫu đồng thời dòng điện và ánh sáng.'],['2_29','MAX3485','Chuyển tín hiệu UART sang RS-485 và ngược lại.']].entries()){
 const x=52+400*i
 await pic(s,id,x,174,371,240,h)
 label(s,h,x,450,371,58,29,true,teal,'center')
 label(s,v,x,526,371,123,25,false,ink,'center')
}
s=page(2,'Lựa chọn bo ESP32 cho Gateway','ESP32 DevKit V1 có nhiều cổng UART phần cứng. Nhóm dùng một cổng cho module MAX3485 và một cổng cho kết nối với máy tính qua USB. ESP32 còn có Wi-Fi để đưa dữ liệu lên hệ thống giám sát. Ở phía Node, nhóm chọn IC ổn áp LD1117S33TR để tạo nguồn 3,3 vôn từ adapter 5 vôn.','Mục 2.3.5.2, 2.3.6 và 2.3.7, hình 2.30 và 2.31. Kết nối theo mục 3.3.2.')
await pair(s,[['2_31','ESP32 DevKit V1','ESP32 DevKit V1','Dùng UART riêng cho đường RS-485 và kết nối USB với máy tính.'],['2_30','Hai mặt module MAX3485','Module MAX3485','Nhận tín hiệu vi sai A/B và chuyển thành dữ liệu UART cho ESP32.']],'Hai thiết bị cùng sử dụng mức logic 3,3 V.')
s=page(3,'Sơ đồ khối phần cứng Node và Gateway','Từ trái sang phải là hai đường đo. Biến dòng đi qua khối đo dòng tới PA0. Photodiode đi qua khối quang tới PA1. STM32 nhận hai điện áp này và chuyển bản tin qua MAX3485 tới Gateway. Các đường màu nâu chỉ nguồn cấp. Đường nét đứt nối ST-Link với Node dùng để nạp chương trình và gỡ lỗi.','Mục 3.1.1, 3.1.2, hình 3.1 và bảng 3.2.')
await pic(s,'3_01',55,136,1170,535,'Sơ đồ nguồn, đường tín hiệu và kết nối nạp chương trình')
s=page(3,'Khối nguồn hạ áp từ 5 V xuống 3,3 V','Adapter cấp 5 vôn qua jack J1. U1 là IC ổn áp tuyến tính LD1117S33TR. Khi cộng dòng dự kiến của các khối, nhóm ước tính dòng tải cực đại khoảng 115,4 miliampe. Nhân dòng này với phần điện áp chênh lệch 1,7 vôn, ta được công suất tỏa nhiệt xấp xỉ 0,196 oát. Đây là phép tính để đánh giá khả năng tản nhiệt của U1.','Mục 3.3.1.1, hình 3.3, bảng 3.13 và công thức 3-1.')
await split(s,'3_03','Khối nguồn LD1117S33TR',[['LD1117S33TR','Cấp 3,3 V cho MCU, hai kênh đo và MAX3485.'],['Dòng tải ước tính','115,4 mA khi các khối cùng hoạt động.'],['Công suất tỏa nhiệt','(5 − 3,3) V × 0,1154 A ≈ 0,196 W']],685)
s=page(3,'STM32 lấy mẫu đồng thời hai kênh','Trên sơ đồ, PA0 đọc kênh dòng và PA1 đọc kênh quang. Bộ định thời phát xung để hai ADC bắt đầu chuyển đổi. DMA chuyển kết quả vào bộ nhớ, giúp CPU có thời gian xử lý từng nhóm mẫu. Để giảm nhiễu nguồn, nhóm đặt các tụ 100 nanofara sát từng chân VDD và bố trí tụ riêng cho nguồn tương tự VDDA.','Mục 3.3.1.2, hình 3.6 và bảng 3.4. Cơ chế Timer–ADC–DMA theo mục 2.3.4.')
await split(s,'3_06','Sơ đồ nguyên lý STM32, dao động, nguồn và SWD',[['Hai ADC 12 bit','PA0 đọc kênh dòng. PA1 đọc kênh quang.'],['Nhịp lấy mẫu','Timer kích hoạt ADC. DMA chuyển mẫu vào bộ nhớ.'],['Mạch phụ trợ','Thạch anh 8 MHz, nút reset và cổng nạp SWD.']],710)
s=page(3,'Điện trở gánh R2 chuyển dòng thành áp','Đầu tiên, nhóm cần chọn điện trở gánh. Với một lượt dây và dòng tải một ampe hiệu dụng, CT cho dòng thứ cấp một miliampe hiệu dụng. Cho dòng đó chạy qua R2 bằng 150 ôm, điện áp trên R2 là 150 milivôn hiệu dụng. Vậy mỗi ampe ở sơ cấp tương ứng 0,15 vôn trên R2. Hệ số này quyết định biên độ sẽ đưa đến ADC.','Mục 3.3.1.3, hình 2.22 của Chương 2 và công thức 3-8 đến 3-10.')
await split(s,'2_22','Nguyên lý biến dòng luồn dây',[['CT 1000:1 và R2 = 150 Ω','Với một lượt dây qua CT, dòng tải 1 A RMS tạo dòng thứ cấp 1 mA RMS.'],['Điện áp trên R2','1 mA × 150 Ω = 150 mV RMS'],['Độ nhạy danh định','0,15 V/A tính theo dòng sơ cấp.']],625)
s=page(3,'Mức nền 1,65 V cho tín hiệu xoay chiều','Điện áp trên R2 đổi dấu theo từng nửa chu kỳ. ADC của STM32 đọc từ 0 đến 3,3 vôn, nên nhóm dùng R4 và R5 bằng nhau để chia đôi nguồn. U3B đệm mức nền này. Khi nối một đầu R2 vào mức nền, tín hiệu ở đầu còn lại dao động quanh 1,65 vôn. Với độ nhạy 0,15 vôn trên ampe, biên độ đỉnh 1,65 vôn tương ứng 11 ampe đỉnh. Đối với sóng sin, đó là khoảng 7,78 ampe hiệu dụng.','Mục 3.3.1.3, công thức 3-11 đến 3-16. Hình 3.7.')
await pic(s,'3_07',52,158,650,492,'Mạch tạo mức nền và đệm điện áp kênh dòng')
block(s,728,159,500,155,'R4 = R5 = 10 kΩ','Cầu chia áp và bộ đệm U3B tạo mức nền giữa dải ADC 0–3,3 V.')
block(s,728,333,500,142,'Giới hạn theo ADC','1,65 V ÷ 0,15 V/A = 11 A đỉnh, tương ứng 7,78 A RMS với sóng sin.')
block(s,728,493,500,154,'Trước chân PA0','U3A đệm tín hiệu. R3 và C12 lọc nhiễu cao tần.')
s=page(3,'Mạch TIA chuyển dòng quang thành điện áp','Ở kênh quang, photodiode D1 phân cực ngược. Khi ánh sáng tăng, dòng quang tăng theo. U4A dùng hồi tiếp qua R6 để chuyển dòng này thành điện áp. Với tín hiệu biến thiên chậm, nếu dòng quang tăng thêm 10 microampe, đầu ra tăng khoảng 100 milivôn so với nền 1,65 vôn. Trên hình nguyên lý, R1 và C1 là ký hiệu chung. Trong mạch của nhóm, R6 đặt độ nhạy và tụ C15 mắc song song với R6 giúp ổn định bộ khuếch đại.','Mục 3.3.1.4, hình 2.27 của Chương 2 và công thức 3-17. Ví dụ tính theo R6.')
await split(s,'2_27','Nguyên lý TIA với điện trở và tụ hồi tiếp',[['Photodiode D1','Phân cực ngược để thu dòng quang khi có ánh sáng.'],['Hồi tiếp trên bo Node','R1 và C1 trên hình tương ứng với R6 = 10 kΩ và C15 = 100 pF trên Node.'],['Ví dụ tính toán','Ở tần số thấp, 10 µA tạo thêm khoảng 100 mV ở đầu ra.']],625)
s=page(3,'Hai kênh cần bộ lọc khác nhau','Dòng tải chủ yếu ở 50 hoặc 60 héc, nên một tầng RC đủ để giữ thành phần cơ bản và giảm nhiễu cao tần. Ở kênh quang, nhiễu có thể tạo đỉnh nhọn giống xung sáng. Nhóm đặt hai tầng RC nối tiếp sau TIA. Khi tính tần số cắt, cần xét tải của tầng thứ hai lên tầng thứ nhất. Để biết xung sáng bị suy giảm bao nhiêu, nhóm sẽ đo đồng thời trước và sau lọc trên mạch đã lắp.','Mục 3.3.1.3 và 3.3.1.4, công thức 3-16 và 3-19. Hình 3.9.')
await pic(s,'3_09',48,145,622,425,'Hai tầng RC nối trực tiếp sau mạch TIA')
block(s,710,160,516,175,'Kênh dòng · PA0','Một tầng 1 kΩ và 100 nF. Tần số cắt tính toán khoảng 1,59 kHz.')
block(s,710,361,516,185,'Kênh quang · PA1','Hai tầng sau TIA, mỗi tầng 1 kΩ và 10 nF. Tần số cắt tổng hợp khoảng 5,96 kHz.')
label(s,'Đo cùng một xung sáng tại đầu ra TIA và tại PA1 để kiểm tra ảnh hưởng của bộ lọc.',55,580,1170,89,26,true,navy,'center')
s=page(3,'Điều khiển chiều truyền RS-485 trên Node','MAX3485 dùng chung cặp A và B để phát và nhận. STM32 dùng PB0 để chọn chiều truyền. Khi mới cấp nguồn, R7 kéo PB0 xuống thấp để Node ở chế độ nhận. Khi phát, STM32 đưa PB0 lên cao và đợi truyền xong bit cuối cùng mới chuyển về nhận. Mạng điện trở ở hai đầu giữ chênh áp dương khi cả hai bên cùng ngừng phát.','Mục 3.3.1.5, hình 3.11 và công thức 3-26, 3-27.')
await split(s,'3_11','Sơ đồ MAX3485 và mạng điện trở trên Node',[['PB0 chọn chiều truyền','Mức 0 để nhận. Mức 1 để phát. R7 giữ chế độ nhận khi khởi động.'],['Kết thúc đường truyền','R9 = 120 Ω. R8 và R10 tạo mức chờ trên cặp A/B.'],['Điện áp chờ tính toán','A − B ≈ 0,293 V khi nối cả hai đầu. Yêu cầu tối thiểu +0,2 V.']],625)
s=page(3,'Kết nối ESP32 và module MAX3485','Ở Gateway, ESP32 cấp 3,3 vôn cho module MAX3485. Chân nhận GPIO16 nối với chân phát TXD của module. Chân phát GPIO17 nối với RXD. GPIO21 điều khiển chiều truyền. Laptop cấp nguồn cho ESP32 qua USB và nhận bản tin qua cùng kết nối đó.','Mục 3.3.2, hình 3.12 và bảng 3.14.')
await pic(s,'3_12',55,146,1170,400,'Kết nối UART2, GPIO21 và đường RS-485 trên Gateway')
label(s,'GPIO16 nhận dữ liệu, GPIO17 phát dữ liệu và GPIO21 chọn chiều truyền.',55,564,1170,55,27,true,teal,'center')
label(s,'USB cấp nguồn cho ESP32 và chuyển bản tin lên máy tính.',55,626,1170,52,26,false,ink,'center')
s=page(3,'Bố trí và đi dây PCB Node trên Altium Designer','Sau khi kiểm tra sơ đồ nguyên lý, nhóm chuyển linh kiện sang PCB hai lớp. Vùng đỏ ở mặt trên nối với nguồn 3V3, vùng xanh ở mặt dưới nối với GND. Đường mạch thông thường và khoảng cách giữa các mạng đồng đều chọn 0,254 milimét. Riêng vùng chân STM32 có bước chân nhỏ, nhóm cho phép thu đường mạch xuống 0,127 milimét để đủ chỗ đi dây.','Mục 3.4.1 đến 3.4.3, hình 3.21 và 3.22.')
await pair(s,[['3_21','Lớp đồng trên PCB Node','Lớp trên','Vùng đổ đồng nối với nguồn 3V3.'],['3_22','Lớp đồng dưới PCB Node','Lớp dưới','Vùng đổ đồng nối với GND.']],'Đường mạch thông thường rộng 0,254 mm. Gần chân STM32, có thể thu xuống 0,127 mm.')
s=page(3,'Từ thiết kế trên Altium đến PCB trần','Nhóm kiểm tra các luật thiết kế trước khi xuất tệp. Gerber mô tả hình dạng các lớp mạch, còn NC Drill mô tả vị trí và kích thước các lỗ khoan. Nhóm gửi hai bộ tệp đến JLCPCB để đặt bo trần. Đây là hai mặt bo nhận về trước khi hàn linh kiện.','Mục 3.4.4 và 3.5.1, hình 3.27 và 3.28.')
await pair(s,[['3_27','Mặt trên PCB trần','Mặt trên PCB trần','Các pad linh kiện, đầu nối và ký hiệu in trên bo.'],['3_28','Mặt dưới PCB trần','Mặt dưới PCB trần','Các lỗ chân linh kiện và điểm nối giữa hai lớp.']],'FR-4 hai lớp, dày 1,6 mm  ·  Kích thước 71,63 × 48,19 mm')
s=page(3,'Hai bo mạch sau khi hàn lắp','Trên bo Node, đầu nối biến dòng nằm bên trái. Photodiode ở góc dưới bên trái, STM32 ở giữa và cầu đấu RS-485 ở bên phải. Bo Gateway dùng ESP32 và module MAX3485 gắn trên bo đục lỗ. Cách lắp này giúp nhóm tiết kiệm chi phí gia công một PCB riêng cho Gateway.','Mục 3.5.2, hình 3.29 và 3.31.')
await pair(s,[['3_29','Bo Node sau khi hàn','Node trên PCB hai lớp','Tích hợp nguồn, hai kênh đo, STM32 và bộ thu phát RS-485.'],['3_31','Bo Gateway sau khi hàn','Gateway trên bo đục lỗ','Gắn ESP32 DevKit V1, module MAX3485 và cầu đấu ba cực.']])
s=page(3,'Kế hoạch đo kiểm từng khối','Nhóm sẽ đo nguồn và mức nền trước để xác nhận điều kiện làm việc của hai kênh. Với kênh dòng, nguồn xoay chiều 12 vôn cấp cho bộ tải điện trở. Với kênh quang, LED tạo xung sáng để quan sát đáp ứng trên máy hiện sóng. Khi từng kênh đã có tín hiệu phù hợp, nhóm sẽ kiểm tra đường truyền bằng cách đối chiếu bản tin trên máy tính với bản tin Node gửi.','Bảng 3.1, 3.10, 3.11 và mục 3.5.3.')
for(const [i,[h,v]] of [['Nguồn và mức nền','Đo nguồn 3,3 V và mức nền 1,65 V trước khi kiểm tra hai kênh.'],['Kênh dòng','Cấp tải thử 12 VAC. Quan sát điện áp trên R2 và kiểm tra đỉnh sóng tại PA0.'],['Kênh quang','Chiếu xung LED. So sánh biên độ và thời gian đáp ứng trước và sau lọc.'],['Đường truyền','Đo điện áp chờ A − B. Đối chiếu bản tin Node gửi với dữ liệu máy tính nhận.']].entries()){
 const y=159+i*127
 label(s,h,55,y,330,95,29,true,teal)
 label(s,v,407,y,810,95,27)
}
s=page(3,'Kết quả thiết kế phần cứng','Đến đây, nhóm em đã hoàn thành thiết kế và hàn lắp hai bo. Điểm chính của thiết kế là đưa dòng điện và ánh sáng về hai đầu vào ADC để đối chiếu cùng thời điểm. Các giá trị điện trở và tụ điện được chọn từ tính toán. Phần cần kiểm chứng tiếp là đáp ứng của mạch quang với xung thực tế, từ đó hiệu chỉnh ngưỡng cảnh báo. Em xin cảm ơn thầy cô đã lắng nghe.','Mục 3.6. Ảnh mặt dưới Node theo hình 3.30.')
await split(s,'3_30','Mặt dưới bo Node sau khi hàn lắp',[['Đã hoàn thành','Thiết kế PCB Node hai lớp, kiểm tra luật thiết kế và hàn lắp cả Node lẫn Gateway.'],['Cần kiểm chứng','Đo đáp ứng của hai kênh trên nguyên mẫu và hiệu chỉnh ngưỡng cảnh báo theo dữ liệu thực nghiệm.']],565,true)
const candidatePath=path.resolve(root,'thesis.pptx')
await (await PresentationFile.exportPptx(deck)).save(candidatePath)
await fs.writeFile(root+'/content.json',JSON.stringify(data))
for(let i=0;i<data.length;i++){
 const pic=await deck.render({slide:i})
 const raw=Buffer.from(await pic.arrayBuffer())
 await fs.writeFile(root+'/d'+(i+1)+'.png',raw)
 await sharp(raw).resize(560).toFile(root+'/v'+(i+1)+'.png')
}
console.log(data.length)
const toolsDir='C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools'
await finalizePresentation({workspaceDir:process.cwd(),candidatePath,finalPath:path.resolve('tmp/interview/output/thesis-final.pptx'),pythonExecutable:'C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:toolsDir+'/inspect_presentation_package_integrity.py',layoutValidatorPath:toolsDir+'/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],fontPolicy:{basis:'design',families:[font]},explicitTotalSlideCount:data.length,verifyArtifactToolImport:true,receiptPath:path.resolve(root,'final-validation.json')})

