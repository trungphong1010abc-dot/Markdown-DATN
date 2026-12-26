import fs from 'node:fs/promises'
import path from 'node:path'
import sharp from 'sharp'
import JSZip from 'jszip'
import {Presentation,PresentationFile} from '@oai/artifact-tool'
import {finalizePresentation} from 'file:///C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs'
process.env.RUNTIME_NODE_MODULES='C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
const root='tmp/interview'
const original=await fs.readFile('Phong_van/Do_an_tot_nghiep_Phat_hien_chop_ho_quang.pptx')
const source=await JSZip.loadAsync(original)
const actual=await JSZip.loadAsync(await fs.readFile('Phong_van/Vietsol_Nguyen_Trung_Phong_PCB_15_phut.pptx'))
const keptImages={1:1,3:2,8:4,9:5,15:3,16:6,17:7,19:8,21:9,22:10,24:11,25:12,28:15,29:16,30:17}
const deck=Presentation.create({slideSize:{width:1280,height:720}})
const times=[25,35,30,35,35,40,35,35,30,35,45,45,55,55,40,50,50,35,30,45,45,45,25]
let elapsed=0
function clock(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0')}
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
 const start=elapsed
 elapsed+=times[data.length]
 const note=clock(start)+' – '+clock(elapsed)+'   |   '+times[data.length]+' giây\n\n'+speech+'\n\nNguồn – '+src
 s.speakerNotes.text=note
 data.push({title,note,seconds:times[data.length],words:speech.split(/\s+/).length})
 if(title){
 label(s,['Chương 1   /   Tổng quan đề tài','Chương 2   /   Cơ sở lý thuyết và lựa chọn linh kiện','Chương 3   /   Thiết kế PCB trên Altium Designer','Chương 3   /   Đo kiểm và tìm lỗi','Chương 2   /   Hệ thống bảo vệ hồ quang công nghiệp','Chương 3   /   Thiết kế phần cứng'][c-1],55,20,1160,36,21,true,teal)
 label(s,title,54,62,1180,69,40,true,navy)
 }
 return s
}
async function pic(s,id,x,y,w,h,alt){
 let input
 if(typeof id==='number'){
 const filename='ppt/media/image'+(id===1?'':id)+'.png'
 const oldIndex=keptImages[id]
 input=oldIndex?await actual.file('ppt/media/image'+(oldIndex===1?'':oldIndex)+'.png').async('nodebuffer'):await source.file(filename).async('nodebuffer')
 }else if(id==='cab'){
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
 const tw=1136-wide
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
let s=page(1,'','Em chào anh chị. Em là Nguyễn Trung Phong, sinh viên Đại học Bách khoa Hà Nội. Đây là bo mạch thu tín hiệu trong đồ án phát hiện chớp hồ quang của nhóm em. Em sẽ bắt đầu từ cách bảo vệ tủ điện trong công nghiệp, rồi trình bày cách nhóm em thiết kế và kiểm tra bo đo.','Đồ án tốt nghiệp của Nguyễn Trung Phong và Lương Thị Ngọc Hà. Mô hình 3D Node theo hình 3.23. Vị trí ứng tuyển theo JD Vietsol, trang 1.')
s.background.fill=navy
label(s,'NGUYỄN TRUNG PHONG',55,45,1100,52,28,true,white)
label(s,'Đại học Bách khoa Hà Nội  ·  EE2  ·  K67',55,99,1100,42,23,false,white)
label(s,'Thiết kế bo đo dòng điện\nvà ánh sáng',52,211,735,146,52,true,white)
label(s,'Nguyên mẫu phát hiện chớp hồ quang điện',55,377,710,85,30,false,'#7CE1CF')
label(s,'Product Engineering Intern  ·  Phần cứng nhúng / PCB',55,562,1155,55,25,true,white)
label(s,'Vietsol',55,620,750,40,24,false,'#7CE1CF')
await pic(s,1,760,166,468,367,'Mô hình 3D bo Node trên Altium Designer')
s=page(1,'Chớp hồ quang trong tủ điện công nghiệp','Đây là ảnh một tủ phân phối hạ thế. Trong cùng một tủ có các đầu nối, thanh cái và thiết bị đóng cắt. Nếu cách điện suy giảm, dòng điện có thể phóng qua khe hở giữa các phần dẫn điện. Hồ quang tạo ra ánh sáng mạnh và nhiệt, gây nguy hiểm cho người đứng gần và có thể làm gián đoạn cấp điện cho cả nhánh tải.','Báo cáo ĐATN demo.docx, chương 1 mục 1.1, 1.2 và hình 1.1. Ảnh minh họa tủ phân phối.')
await split(s,2,'Tủ phân phối hạ thế trong hình 1.1',[['Vị trí cần giám sát','Đầu cáp, thanh cái và khoang máy cắt là các vị trí có thể xuất hiện hồ quang.'],['Dấu hiệu và hậu quả','Chớp sáng mạnh kèm nhiệt có thể gây bỏng, làm hỏng thiết bị và gián đoạn cấp điện.']],592)
s=page(1,'Vì sao cần đo cả ánh sáng và dòng điện?','Khi kỹ thuật viên mở tủ và chiếu đèn, cảm biến cũng có thể thấy ánh sáng tăng đột ngột. Dòng điện cũng có thể tăng khi đóng thêm tải. Vì vậy, nhóm em muốn đối chiếu hai dấu hiệu trong cùng khoảng thời gian. Trước khi chọn linh kiện, nhóm tìm hiểu cách các thiết bị công nghiệp phối hợp hai tín hiệu này.','Chương 1 bản Word, mục 1.1. Chương 2 mục 2.1 và 2.1.3.')
label(s,'Ánh sáng tăng đột ngột',55,195,565,76,35,true,teal)
label(s,'Đèn thao tác cũng có thể tạo ra một xung sáng trong tủ.',55,281,535,115,29)
label(s,'Dòng điện vượt ngưỡng',656,195,570,76,35,true,teal)
label(s,'Dòng điện có thể tăng khi đóng thêm tải trên nhánh.',656,281,535,115,29)
label(s,'Mục tiêu của nguyên mẫu',55,473,1160,62,30,true,navy)
label(s,'Đối chiếu hai dấu hiệu theo thời gian để cảnh báo sự kiện nghi ngờ hồ quang trên mô hình thử nghiệm.',55,548,1130,108,30)
s=page(5,'Cảm biến quang 1S30 và mô-đun bảo vệ 1S23','Nhóm em tham khảo hệ thống của Mors Smitt. Cảm biến 1S30 đặt trong khoang tủ và gửi tín hiệu về mô-đun 1S23. Khi ánh sáng vượt ngưỡng, mô-đun phát xung tới rơ-le bảo vệ. Thời gian tác động dưới hai mili giây là thông số của riêng 1S23. Đây là thiết bị tham khảo để nhóm hiểu cách thu và xử lý tín hiệu quang.','Chương 2 mục 2.1.1, hình 2.1 và bảng 2.1.')
await split(s,3,'Cảm biến 1S30 và mô-đun 1S23 của Mors Smitt',[['Cảm biến điểm 1S30','Thu ánh sáng tại khoang giám sát và chuyển thành tín hiệu điện.'],['Mô-đun 1S23','Nhận tín hiệu từ một hoặc hai cảm biến. Khi vượt ngưỡng, mô-đun gửi xung tới rơ-le.'],['Thời gian tác động','Dưới 2 ms theo thông số của mô-đun 1S23.']],460)
s=page(5,'Biến dòng công nghiệp dùng để đo và bảo vệ','Biến dòng, hay CT, đưa dòng xoay chiều lớn về mức nhỏ hơn ở phía thứ cấp. Loại đo lường ưu tiên độ chính xác trong dải vận hành bình thường. Loại bảo vệ cần duy trì độ chính xác khi dòng tăng cao do sự cố để rơ-le có đủ thông tin tác động. Dòng thứ cấp định mức một hoặc năm ampe thường gặp trong công nghiệp.','Chương 2 mục 2.1.2, hình 2.2 và 2.3.')
await pair(s,[[4,'AcuCT S125','CT đo lường AcuCT S125','Cấp chính xác 0,2. Cấp tín hiệu cho đồng hồ trong dải dòng vận hành.'],[5,'Circutor TRP80','CT bảo vệ TRP80','Tỷ số 1200/5 A, cấp 5P20. Cấp tín hiệu cho rơ-le khi có dòng sự cố.']],'Dòng thứ cấp định mức thường gặp trong công nghiệp là 1 A hoặc 5 A.')
s=page(5,'Phối hợp quang và dòng trên một nhánh tủ điện','Hai điểm đỏ trên sơ đồ là hai cảm biến đặt ở khoang biến dòng và khoang đầu cáp. Cả hai cùng nối về 1S23. Rơ-le nhận xung từ mô-đun quang và nhận tín hiệu dòng từ CT của nhánh. Khi đủ điều kiện bảo vệ, rơ-le ra lệnh mở máy cắt phía trên để cô lập nhánh đó. Nhóm em vận dụng nguyên tắc phối hợp hai tín hiệu vào nguyên mẫu cảnh báo trong phòng thí nghiệm.','Chương 2 mục 2.1.3.1 và hình 2.7. Phạm vi nguyên mẫu theo chương 1 mục 1.7.')
await split(s,6,'Sơ đồ bảo vệ khoang đầu cáp và biến dòng',[['Hai vị trí thu ánh sáng','Cảm biến 1S30 tại khoang CT và khoang đầu cáp cùng nối về 1S23.'],['Rơ-le nhận hai tín hiệu','1S23 báo chớp sáng. CT cung cấp tín hiệu dòng của nhánh.'],['Cô lập nhánh sự cố','Rơ-le ra lệnh mở máy cắt khi đủ điều kiện bảo vệ.']],495)
s=page(2,'Chọn cảm biến cho nguyên mẫu','Với bo thử, nhóm chọn CT mini để đưa tín hiệu về mức miliampe. Dây tải luồn qua lõi một lần tạo thành cuộn sơ cấp. Dòng thứ cấp bằng một phần nghìn dòng sơ cấp. Ở kênh quang, nhóm chọn photodiode BPW 34 S-Z. Khi ánh sáng chiếu vào vùng nhạy sáng, linh kiện tạo dòng quang nhỏ. Cả hai kênh đều cần chuyển dòng thành điện áp trước khi đưa vào ADC.','Chương 2 mục 2.3.1, 2.3.2, hình 2.21, 2.23 và bảng 2.4. Tỷ số CT 1000:1 với một lượt dây.')
await pair(s,[[8,'Biến dòng mini','DL-CT08CL6-1000/1','Tỷ số 1000:1 với một lượt dây qua lõi. Dòng thứ cấp ở mức miliampe.'],[9,'Photodiode SMD','BPW 34 S-Z','Vùng nhạy sáng 7,02 mm². Photodiode chuyển ánh sáng thành dòng quang.']],'Hai kênh đều cần mạch chuyển dòng điện thành điện áp trước ADC.')
s=page(2,'Linh kiện xử lý tín hiệu trên Node','MCP6002 làm việc với nguồn đơn ba phẩy ba vôn. Nhóm dùng nó để đệm kênh dòng và chuyển dòng quang thành điện áp. STM32 có hai ADC để thu hai tín hiệu cùng lúc. MAX3485 nối UART với đường truyền vi sai. Khi lập danh mục linh kiện, em đối chiếu mã đặt hàng, sơ đồ chân và footprint. Ví dụ, U3 và U4 dùng MCP6002 vỏ SOIC tám chân.','Chương 2 mục 2.3.3 đến 2.3.5, hình 2.25, 2.28, 2.29. Chương 3 bảng 3.5 và 3.6. Hình MCP6002 minh họa sơ đồ chân.')
for(const [i,[id,h,v]] of [[10,'MCP6002','Đệm tín hiệu dòng và chuyển dòng quang thành điện áp.'],[11,'STM32F103C8T6','Hai ADC 12 bit lấy mẫu đồng thời hai kênh.'],[12,'MAX3485','Chuyển tín hiệu UART sang RS-485 và ngược lại.']].entries()){
 const x=52+400*i
 await pic(s,id,x,160,371,227,h)
 label(s,h,x,408,371,55,29,true,teal,'center')
 label(s,v,x,471,371,106,25,false,ink,'center')
}
label(s,'Danh mục linh kiện của Node ghi U3 và U4 là MCP6002-I/SN, vỏ SOIC-8.',55,607,1170,65,25,true,navy,'center')
s=page(2,'Gateway nhận dữ liệu từ Node qua RS-485','Nhóm chọn ESP32 vì có thể dành một UART cho module MAX3485 và một cổng để kết nối máy tính qua USB. Trên cặp dây A và B, bộ thu đọc hiệu điện áp nên giảm ảnh hưởng của nhiễu chung. Gateway chuyển dữ liệu qua USB để lưu tại chỗ và dùng MQTT cho giám sát từ xa.','Chương 2 mục 2.2.1, 2.2.2.3, 2.2.3.4, 2.3.5.2, 2.3.6 và hình 2.30, 2.31.')
await pair(s,[[13,'ESP32 DevKit V1','ESP32 DevKit V1','Tách UART giao tiếp RS-485 khỏi đường USB–UART lên máy tính.'],[14,'Module MAX3485','Module MAX3485','Đọc hiệu điện áp A − B để giảm ảnh hưởng của nhiễu chung trên hai dây.']],'Gateway dùng USB để lưu dữ liệu tại chỗ và MQTT để giám sát từ xa.')
s=page(6,'Sơ đồ khối từ cảm biến đến máy tính','Hai đường đo ở bên trái đi vào STM32. PA0 nhận điện áp kênh dòng và PA1 nhận kênh quang. Node xử lý tại chỗ rồi gửi bản tin qua MAX3485 sang Gateway. Đường màu nâu là nguồn cấp, còn đường nét đứt nối ST-Link với Node dùng để nạp và gỡ lỗi. Em sẽ đi vào từng khối, bắt đầu từ nguồn cấp.','Chương 3 mục 3.1.2, hình 3.1 và bảng 3.2.')
await pic(s,15,55,132,1170,496,'Sơ đồ nguồn, hai kênh ADC, RS-485 và USB')
label(s,'Node lấy mẫu và xử lý tại chỗ. Gateway chuyển dữ liệu qua USB.',55,632,1170,55,26,true,teal,'center')
s=page(6,'Kiểm tra công suất và nhiệt của bộ ổn áp','Adapter cấp năm vôn cho Node. LD1117 hạ xuống ba phẩy ba vôn để cấp cho vi điều khiển, hai mạch đo và bộ thu phát. Với ổn áp tuyến tính, em cần tính công suất tỏa nhiệt.\n\nTheo bảng dự toán, tổng dòng khoảng một trăm mười lăm miliampe. Nhân với chênh lệch một phẩy bảy vôn, công suất gần không phẩy hai oát. Với nhiệt trở giả định và môi trường ba mươi độ, nhiệt độ mối nối ước tính khoảng năm mươi hai độ C.','Chương 3 mục 3.3.1.1, hình 3.3, bảng 3.13 và công thức 3-1 đến 3-3. Giá trị tính toán với RθJA = 110 °C/W.')
await split(s,16,'Sơ đồ khối nguồn LD1117S33TR',[['LD1117S33TR','Hạ 5 V xuống 3,3 V. Dòng tải dự toán khoảng 115,4 mA.'],['Công suất tỏa nhiệt','(5 − 3,3) V × 0,1154 A ≈ 0,196 W'],['Nhiệt độ ước tính','Mối nối khoảng 51,6 °C với môi trường 30 °C và nhiệt trở 110 °C/W.']],652)
s=page(6,'STM32 lấy mẫu đồng thời hai kênh','Để đối chiếu hai tín hiệu, nhóm dùng hai ADC mười hai bit của STM32. Timer tạo nhịp lấy mẫu, DMA chuyển mẫu vào bộ nhớ để CPU xử lý theo nhóm.\n\nTrên sơ đồ, VDD cấp cho phần số, VDDA cấp cho phần tương tự. Mỗi chân VDD có tụ một trăm nanofara đặt gần chân nguồn để giảm diện tích vòng dòng điện. VDDA có tụ lọc riêng để hạn chế nhiễu ảnh hưởng đến phép đo.','Chương 2 mục 2.3.4. Chương 3 mục 3.3.1.2, hình 3.6 và bảng 3.4.')
await split(s,17,'Sơ đồ nguyên lý STM32F103C8T6',[['Hai ADC 12 bit','PA0 đọc kênh dòng. PA1 đọc kênh quang.'],['Nhịp lấy mẫu','Timer kích hoạt ADC. DMA chuyển mẫu vào bộ nhớ.'],['Nguồn và gỡ lỗi','Tụ 100 nF sát từng chân VDD. VDDA có tụ lọc riêng. H1 nối ST-Link qua SWD.']],701)
s=page(6,'Kênh dòng dùng điện trở gánh 150 Ω','Với tỷ số một nghìn trên một, một ampe hiệu dụng ở sơ cấp tạo một miliampe ở thứ cấp. Qua R2 bằng một trăm năm mươi ôm, ta được một trăm năm mươi milivôn hiệu dụng. Nếu tăng R2, tín hiệu nhỏ dễ đọc hơn nhưng tín hiệu lớn sẽ chạm giới hạn ADC sớm hơn.\n\nVì ADC chỉ đọc từ không đến ba phẩy ba vôn, nhóm dùng R4 và R5 chia đôi nguồn. U3B đệm mức nền, còn U3A đệm tín hiệu trước bộ lọc. Với sóng sin, giới hạn tính theo ADC khoảng bảy phẩy tám ampe hiệu dụng. Dải thực tế còn phụ thuộc vào CT và op-amp.','Chương 3 mục 3.3.1.3, hình 3.7 và công thức 3-8 đến 3-16. Tỷ số CT 1000:1 với một lượt dây.')
await split(s,19,'Mạch đo dòng, đệm tín hiệu và tạo mức nền',[['Độ nhạy 0,15 V/A','1 A RMS qua CT tạo 1 mA RMS ở thứ cấp. R2 = 150 Ω cho 150 mV RMS.'],['Mức nền 1,65 V','R4 = R5 = 10 kΩ. U3B đệm mức nền để ADC đọc cả hai nửa chu kỳ.'],['Giới hạn lý thuyết','Khoảng 7,78 A RMS với sóng sin, tính theo dải ADC 0–3,3 V.']],605)
s=page(6,'Kênh quang dùng TIA và hai tầng lọc RC','Ở kênh quang, photodiode phân cực ngược. Mạch TIA chuyển dòng quang thành điện áp. Với điện trở hồi tiếp mười kilôôm, dòng quang tăng mười microampe sẽ làm điện áp tăng khoảng một trăm milivôn ở tần số thấp. Tụ C15 giúp ổn định mạch.\n\nSau TIA là hai tầng RC nối tiếp. Mỗi tầng có điện trở một kilôôm và tụ mười nanofara. Tần số cắt tổng hợp khoảng sáu kilôhéc. Lọc giúp giảm đỉnh nhiễu nhưng cũng có thể làm xung ngắn thấp đi. Vì vậy em sẽ đo cùng một xung ở đầu ra TIA và tại PA1.','Chương 3 mục 3.3.1.4, hình 3.9 và công thức 3-17 đến 3-19. Ví dụ 10 µA là phép tính.')
await split(s,21,'Sơ đồ photodiode, U4A và hai tầng RC',[['Hồi tiếp TIA','R6 = 10 kΩ đặt độ nhạy. C15 = 100 pF giúp ổn định mạch.'],['Hai tầng RC sau TIA','Mỗi tầng 1 kΩ và 10 nF. Tần số cắt tổng hợp tính được khoảng 5,96 kHz.'],['Điểm đo trên bo','So sánh biên độ và độ rộng xung tại đầu ra U4A và chân PA1.']],605)
s=page(6,'Điều khiển chiều truyền trên RS-485','Node và Gateway dùng chung cặp A và B. R7 giữ PB0 ở mức thấp để Node mặc định nhận. Khi phát, firmware đưa PB0 lên cao và đợi truyền xong bit cuối mới chuyển về nhận. Nếu đổi chiều sớm, Gateway có thể nhận thiếu phần cuối bản tin. Khi cả hai đầu ngừng phát, em sẽ đo chênh áp A trừ B để kiểm tra mức chờ.','Chương 3 mục 3.3.1.5, 3.3.2, hình 3.11, bảng 3.1 và bảng 3.14.')
await split(s,22,'MAX3485 và mạch phân cực trên Node',[['PB0 điều khiển MAX3485','Mức 0 để nhận, mức 1 để phát. R7 giữ chế độ nhận khi khởi động.'],['Giao diện phần cứng và firmware','Chờ cờ TC báo truyền xong bit cuối rồi mới đưa PB0 về 0.'],['Điện áp chờ A − B','Tính toán cho cả bus khoảng 0,293 V. Mức cần kiểm tra tối thiểu +0,2 V.']],585)
s=page(3,'Bố trí nguồn, mass và tín hiệu trên PCB','Trên bo Node, mặt trên đổ đồng nguồn ba phẩy ba vôn. Mặt dưới đổ đồng mass. Hai khối đo nằm bên trái, STM32 ở giữa và bộ thu phát bên phải.\n\nKhi rà soát layout, em sẽ kiểm tra đường từ photodiode đến đầu vào op-amp, vị trí tụ lọc sát chân nguồn và đường hồi dòng dưới các đường tín hiệu nhạy. Với bo hai lớp, em ưu tiên giữ vùng mass liên tục để dòng hồi có đường về ngắn.','Chương 3 mục 3.3.1.2 và 3.4.3, hình 3.21 và 3.22. Các điểm rà soát là cách kiểm tra đề xuất.')
await pair(s,[[24,'Lớp đồng trên Node','Lớp trên · 3V3','Hai khối đo ở phía trái, STM32 ở giữa và MAX3485 ở phía phải.'],[25,'Lớp đồng dưới Node','Lớp dưới · GND','Rà soát đường hồi dòng và các khe hở trên vùng đồng mass.']],'Tụ lọc nguồn cần nằm sát chân IC để giảm diện tích vòng dòng điện.')
s=page(3,'Rà soát lỗi khoảng cách giữa hai pad STM32','Đây là ví dụ từ lần chạy DRC ngày hai mươi lăm tháng mười một. File PCB đã được cập nhật sau đó. Altium báo hai pad đầu tiên của U2 cách nhau không phẩy hai hai milimét, thấp hơn luật chung.\n\nLuật trên hình chỉ điều chỉnh độ rộng đường mạch. Để xử lý lỗi khoảng cách, em sẽ kiểm tra footprint theo bản vẽ vỏ LQFP và đối chiếu giới hạn gia công. Nếu phù hợp, em sẽ xem xét đặt luật riêng cho vùng này rồi chạy lại DRC trên phiên bản chuẩn bị gửi đi.','Altium_DATN/Project Outputs for PCB_DATN/Design Rule Check - PCB_DATN.drc, ngày 25/11/2026, Clearance Constraint, U2-1 và U2-2. Chương 3 mục 3.4.2, hình 3.17. PCB_DATN.PcbDoc được cập nhật ngày 10/12/2026. Hướng xử lý là đề xuất.')
await split(s,'3_17','Luật Width trong vùng U2_ESCAPE trên lớp trên',[['Lần kiểm tra DRC ngày 25/11/2026','Hai pad U2-1 và U2-2 cách nhau 0,22 mm. Luật chung yêu cầu 0,254 mm.'],['Độ rộng đường mạch','Trong vùng U2, đường mạch có thể thu xuống 0,127 mm. Luật này không đổi khoảng cách giữa hai pad.'],['Cách xử lý đề xuất','Kiểm tra footprint và giới hạn gia công. Rà soát luật khoảng cách rồi chạy lại DRC.']],570)
s=page(3,'Kiểm tra bộ tệp trước khi đặt gia công','Nhóm xuất Gerber cho các lớp đồng, mặt nạ hàn, chữ in và đường bao. NC Drill mô tả lỗ khoan. Trên bo này có lỗ tròn có mạ, lỗ bắt vít không mạ và lỗ rãnh cho jack nguồn. Em sẽ mở lại bộ tệp để kiểm tra vị trí, kích thước lỗ và đường bao trước khi gửi gia công.','Chương 3 mục 3.4.4 và hình 3.25. Altium_DATN/Project Outputs for PCB_DATN/PCB_DATN.DRR. Kiểm tra lại dữ liệu xuất là phương án đề xuất.')
await pic(s,'3_25',55,153,1170,290,'Các tệp Gerber và NC Drill của Node')
block(s,55,467,520,170,'Gerber','Hai lớp đồng, mặt nạ hàn, chữ in và đường bao bo mạch.')
block(s,642,467,580,170,'NC Drill','Lỗ tròn có mạ, lỗ tròn không mạ và lỗ rãnh có mạ cho jack nguồn.')
s=page(3,'Nguyên mẫu sau khi hàn lắp','Đây là hai bo đã hàn. Trên Node, đầu nối CT nằm bên trái, photodiode ở góc dưới, STM32 ở giữa và cầu đấu RS-485 ở bên phải. Gateway dùng ESP32 và module MAX3485 trên bo đục lỗ để tiết kiệm chi phí gia công.','Chương 3 mục 3.4.4, 3.5.2 và hình 3.29, 3.31.')
await pair(s,[[28,'Mặt trên Node đã hàn','Node · PCB hai lớp','Đầu nối CT, photodiode, STM32 và cầu đấu RS-485 trên cùng một bo.'],[29,'Mặt trên Gateway đã hàn','Gateway · Bo đục lỗ','ESP32 DevKit V1, module MAX3485 và cầu đấu ba cực.']],'PCB Node dùng FR-4 dày 1,6 mm, kích thước 71,63 × 48,19 mm.')
s=page(4,'Đưa bo vào hoạt động lần đầu','Với bo mới, em sẽ kiểm tra chiều linh kiện, cực tính tụ và các mối hàn. Khi chưa cấp nguồn, em dùng đồng hồ kiểm tra ngắn mạch giữa năm vôn, ba phẩy ba vôn và mass.\n\nSau đó em cấp nguồn có giới hạn dòng. Nếu dòng tăng bất thường, em sẽ ngắt nguồn để kiểm tra. Khi nguồn ổn định, em đo đầu ra U1, mức nền U3B và độ gợn nguồn trước khi nạp chương trình qua ST-Link.','Chương 3 bảng 3.1, mục 3.3.1.2 và 3.5.3. Trình tự cấp nguồn giới hạn dòng là phương án đề xuất. Các mức điện áp là mục tiêu kiểm tra.')
for(const [i,[h,v]] of [['Trước khi cấp nguồn','Kiểm tra chiều linh kiện, mối hàn và ngắn mạch giữa 5 V, 3V3 và GND.'],['Cấp nguồn 5 V','Giới hạn dòng và theo dõi dòng tiêu thụ. Đo đầu ra U1 với mục tiêu 3,3 V ±1%.'],['Kiểm tra tín hiệu nền','Đo mức nền 1,65 V tại U3B. Dùng máy hiện sóng kiểm tra độ gợn của nguồn.'],['Nạp chương trình thử','Kết nối ST-Link qua SWD. Đối chiếu điện áp tại chân ADC với mã đọc được.']].entries()){
 const y=155+i*129
 label(s,h,55,y,350,90,29,true,teal)
 label(s,v,420,y,797,90,26)
}
s=page(4,'Kiểm tra hai kênh bằng tín hiệu mẫu','Bộ tải gồm ba điện trở năm mươi ôm mắc song song. Với nguồn danh định mười hai vôn xoay chiều, mỗi nhánh tạo khoảng không phẩy hai bốn ampe. Theo độ nhạy của mạch, điện áp dự kiến trên R2 tăng từ ba mươi sáu lên một trăm lẻ tám milivôn khi dùng cả ba nhánh.\n\nỞ kênh quang, em dùng LED tạo xung và đo đồng thời trước, sau lọc để so sánh biên độ và độ rộng xung.','Chương 3 bảng 3.1, 3.10, 3.11 và công thức 3-8 đến 3-10. Giá trị dự kiến tính với 12 V RMS, tải 50 Ω mỗi nhánh và một lượt dây qua CT.')
label(s,'Kênh dòng · Tải 12 VAC',55,157,600,65,30,true,teal)
label(s,'Mỗi nhánh dùng một điện trở 50 Ω.\nGiá trị hiệu dụng dự kiến',55,230,570,109,26)
for(const [i,row] of [['Tải','Dòng sơ cấp','Áp trên R2'],['1 nhánh','0,24 A','36 mV'],['2 nhánh','0,48 A','72 mV'],['3 nhánh','0,72 A','108 mV']].entries()){
 row.forEach((value,j)=>label(s,value,[55,219,436][j],344+52*i,[155,211,181][j],48,25,true,i===0?teal:navy))
}
label(s,'Kênh quang · Xung LED',656,157,570,65,30,true,teal)
label(s,'Đo đồng thời bằng máy hiện sóng tại đầu ra TIA và chân PA1.',656,230,558,109,26)
label(s,'So sánh biên độ, độ rộng xung và thời gian trở về mức nền.',656,351,564,148,27,true,navy)
label(s,'Ghi điều kiện thử, giá trị dự kiến và số đo thực tế cho từng lần kiểm tra.',55,602,1170,70,26,false,ink,'center')
s=page(4,'Tìm lỗi khi dữ liệu kênh quang sai lệch','Giả sử PA1 ổn định ở một phẩy sáu lăm vôn. Với điện áp tham chiếu ba phẩy ba vôn, ADC mười hai bit sẽ cho mã gần hai nghìn không trăm bốn mươi tám.\n\nEm sẽ đọc mẫu thô bằng ST-Link. Nếu mẫu sai, em kiểm tra nguồn tương tự, cấu hình kênh và thời gian lấy mẫu. Nếu mẫu đúng, em kiểm tra thứ tự dữ liệu trong DMA rồi đối chiếu bản tin tại Node và Gateway để tìm nơi dữ liệu bắt đầu sai lệch.','Tình huống giả định phục vụ phỏng vấn. Chương 3 bảng 3.1 và mục 3.3.1.2. Chương 2 mục 2.3.4. Mã lý tưởng xấp xỉ 1,65 / 3,3 × 4096.')
label(s,'Tình huống giả định',55,151,1140,59,28,true,teal)
label(s,'PA1 = 1,65 V  ·  VREF = 3,3 V  ·  ADC 12 bit',55,221,1170,68,36,true,navy)
label(s,'Mã ADC kỳ vọng gần 2048 khi tín hiệu ổn định.',55,296,1160,57,27)
block(s,55,412,550,190,'Mẫu thô sai','Kiểm tra VDDA, kênh ADC, thời gian lấy mẫu và giá trị đọc qua ST-Link.')
block(s,652,412,570,190,'Mẫu thô đúng, bản tin sai','Kiểm tra thứ tự mẫu trong DMA và đối chiếu dữ liệu tại Node, Gateway và máy tính.')
s=page(4,'Từ sơ đồ nguyên lý đến bo mạch mẫu','Nhóm em đã hoàn thành thiết kế và hàn lắp hai bo. Bước tiếp theo là kiểm chứng đáp ứng của mạch quang sau lọc. Tại Vietsol, em muốn phát triển thêm kỹ năng rà soát PCB và tìm lỗi trên bo mẫu. Em cảm ơn anh chị.','Chương 3 mục 3.5 và 3.6. JD Vietsol trang 1–2, vị trí Product Engineering Intern.')
await split(s,30,'Mặt dưới bo Node sau khi hàn',[['Kết quả của nhóm','Hoàn thành sơ đồ nguyên lý, PCB Node hai lớp và hàn lắp Node cùng Gateway.'],['Bước kiểm chứng tiếp theo','Đo đáp ứng thực tế của hai kênh và dùng dữ liệu để hiệu chỉnh ngưỡng cảnh báo.']],555,true)
const candidatePath=path.resolve(root,'vietsol.pptx')
await (await PresentationFile.exportPptx(deck)).save(candidatePath)
await fs.writeFile(root+'/vietsol.json',JSON.stringify(data))
for(let i=0;i<data.length;i++){
 const pic=await deck.render({slide:i})
 const raw=Buffer.from(await pic.arrayBuffer())
 await fs.writeFile(root+'/vs'+(i+1)+'.png',raw)
 await sharp(raw).resize(560).toFile(root+'/pv'+(i+1)+'.png')
}
console.log(elapsed,data.map(a=>[a.seconds,a.words]))
const toolsDir='C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools'
await finalizePresentation({workspaceDir:process.cwd(),candidatePath,finalPath:path.resolve('tmp/interview/output/vs-revised.pptx'),pythonExecutable:'C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:toolsDir+'/inspect_presentation_package_integrity.py',layoutValidatorPath:toolsDir+'/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],fontPolicy:{basis:'design',families:[font]},explicitTotalSlideCount:data.length,verifyArtifactToolImport:true,receiptPath:path.resolve(root,'vs-revised-validation.json')})
