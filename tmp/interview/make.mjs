import fs from 'node:fs/promises'
import path from 'node:path'
import sharp from 'sharp'
import {Presentation, PresentationFile} from '@oai/artifact-tool'
import {finalizePresentation} from 'file:///C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools/artifact_tool_utils.mjs'
const workspaceDir=process.cwd()
process.env.RUNTIME_NODE_MODULES='C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
const root='tmp/interview'
const dir='Báo cáo đồ án tốt nghiệp/hinh_chuong_3'
const files=await fs.readdir(dir)
const deck=Presentation.create({slideSize:{width:1280,height:720}})
const navy='#122E42', teal='#006E68', ink='#203C4C'
const font='Arial'
const scripts=[]
function slide(time,script,source){
 const s=deck.slides.add()
 s.background.fill='#FFFFFF'
 const note=time+'\n\n'+script+'\n\nNguồn – '+source
 s.speakerNotes.text=note
 scripts.push(script.split(/\s+/).length)
 return s
}
function label(s,t,x,y,w,h,size,bold=false,color=ink,align='left'){
 const shape=s.shapes.add({geometry:'textbox',name:t.slice(0,35),position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}})
 shape.text=t
 shape.text.style={typeface:font,fontSize:size,bold,color,alignment:align,verticalAlignment:'middle',insets:{left:0,right:0,top:0,bottom:0},wrap:'square',autoFit:'none'}
}
function title(s,t){label(s,t,55,28,1170,75,43,true,navy)}
async function photo(s,id,x,y,w,h,alt){
 const file=files.find(f=>f.startsWith('3_'+id+'_'))
 const img=sharp(path.join(dir,file))
 const {width,height}=await img.metadata()
 const k=Math.min(w/width,h/height)
 const a=width*k,b=height*k
 const blob=await img.resize({width:1600,withoutEnlargement:true}).png().toBuffer()
 s.images.add({blob,contentType:'image/png',alt,fit:'contain',position:{left:x+(w-a)/2,top:y+(h-b)/2,width:a,height:b}})
}
let s=slide('00:00 – 00:40',`Em chào anh chị. Em là Nguyễn Trung Phong. Trong đồ án này, nhóm em khảo sát bài toán phát hiện chớp hồ quang ở tủ phân phối 0,4 kilôvôn tại khu vực lò hơi của nhà máy Garmex Sài Gòn. Nếu hồ quang xuất hiện ở đầu nối, nó có thể tạo ra một chớp sáng rất mạnh. Nhóm em thiết kế nguyên mẫu cảnh báo trên mô hình hạ thế trong phòng thí nghiệm. Đây là bo Node của nhóm. Em sẽ trình bày cách bo này đo ánh sáng và dòng điện cùng lúc.`,'Báo cáo ĐATN demo.docx, chương 1 mục 1.1, 1.2, 1.6 và 1.7. Chương 3 hình 3.23.')
label(s,'Phát hiện chớp hồ quang\ntrong tủ điện công nghiệp',48,144,612,174,46,true,navy)
label(s,'Nguyên mẫu cảnh báo trên mô hình hạ thế trong phòng thí nghiệm',50,339,580,98,28,true,teal)
label(s,'Nguyễn Trung Phong',50,519,560,55,26,false,ink)
await photo(s,'23',665,80,570,550,'Mô hình 3D bo Node trên Altium Designer')
s=slide('00:40 – 01:35',`Giả sử một kỹ thuật viên chiếu đèn vào tủ. Cảm biến quang có thể ghi nhận ánh sáng tăng đột ngột. Còn khi đóng thêm tải, dòng điện trên nhánh cũng có thể tăng. Để giảm cảnh báo nhầm, nhóm em đặt ra hai điều kiện. Ánh sáng phải tăng đột ngột và dòng điện trên nhánh đó phải vượt ngưỡng trong cùng khoảng thời gian.

Vậy làm sao để đo được cả hai? Em dùng photodiode để biến ánh sáng thành dòng điện nhỏ. Với kênh dòng, dây tải đi qua biến dòng một lượt để tạo ra dòng thứ cấp. Vi điều khiển đọc điện áp, nên mỗi kênh cần một mạch chuyển dòng thành áp riêng. Hai tín hiệu sau đó được lấy mẫu đồng thời trên Node.`,'Báo cáo ĐATN demo.docx, chương 1 mục 1.1 và 1.4. Chương 2 mục 2.1, 2.3.1 và 2.3.2. Chương 3 mục 3.3.1.3 và 3.3.1.4.')
title(s,'Vì sao cần đo cả dòng điện và ánh sáng?')
label(s,'Điều kiện cảnh báo dự kiến',55,128,1170,94,33,true,teal)
label(s,'Biến dòng CT',55,275,420,64,36,true,navy)
label(s,'Dòng điện trên nhánh tải vượt ngưỡng.',55,356,565,83,29)
label(s,'Photodiode BPW 34 S-Z',650,275,577,64,36,true,navy)
label(s,'Ánh sáng trong khoang tủ tăng đột ngột.',650,356,565,83,29)
label(s,'STM32 lấy mẫu đồng thời để kiểm tra hai dấu hiệu có cùng xuất hiện hay không.',55,532,1170,86,29,false,ink)
s=slide('01:35 – 02:35',`Nhìn từ trái sang phải, hai khối đo nằm trên Node. STM32F103C8T6 dùng hai bộ ADC 12 bit để lấy mẫu đồng thời. Chân PA0 nhận điện áp kênh dòng, còn PA1 nhận điện áp kênh quang. Node xử lý dữ liệu tại chỗ rồi gửi bản tin qua UART tới IC MAX3485.

Từ đây, dữ liệu đi trên cặp dây A và B của đường RS-485. Em chọn truyền vi sai vì khi nhiễu tác động gần như nhau lên cả hai dây, bộ thu lấy hiệu điện áp giữa chúng nên giảm được ảnh hưởng của phần nhiễu chung. Với một Node và một Gateway, nhóm dùng kết nối điểm tới điểm. Ở đầu nhận, ESP32 chuyển dữ liệu qua USB để máy tính ghi lại. Gateway cũng có thể gửi dữ liệu qua MQTT để giám sát từ xa.`,'Chương 2 mục 2.2.1 và 2.3. Chương 3 hình 3.1, bảng 3.2 và mục 3.3.1.2.')
title(s,'Đường đi của tín hiệu từ Node đến máy tính')
await photo(s,'01',58,111,1164,505,'Sơ đồ khối hệ thống Node và Gateway')
label(s,'STM32 xử lý tại chỗ. ESP32 chuyển dữ liệu về máy tính qua USB.',50,632,1180,55,27,true,teal,'center')
s=slide('02:35 – 04:00',`Ở kênh dòng, em chọn điện trở gánh R2 bằng 150 ôm. Biến dòng có tỷ số một nghìn trên một. Với một lượt dây sơ cấp, nếu dòng tải là một ampe hiệu dụng thì dòng thứ cấp là một miliampe hiệu dụng. Nhân với 150 ôm, em được 150 milivôn hiệu dụng trên R2.

Vấn đề là điện áp này đổi dấu theo dòng xoay chiều, trong khi ADC chỉ đọc từ 0 đến 3,3 vôn. Vì vậy, em dùng hai điện trở 10 kiloôm chia đôi nguồn, rồi dùng U3B làm bộ đệm để tạo mức nền 1,65 vôn. Một đầu R2 nối vào mức nền này. Điện áp ở đầu kia dao động quanh 1,65 vôn, nên ADC đọc được cả hai nửa chu kỳ.

Từ độ nhạy 0,15 vôn trên ampe, em tính được biên độ dòng đỉnh tối đa theo dải ADC là 11 ampe. Với sóng sin, con số đó tương ứng khoảng 7,78 ampe hiệu dụng. Đây là giới hạn tính toán theo ADC của nguyên mẫu trong phòng thí nghiệm. Khi đo thực tế, em sẽ kiểm tra dạng sóng tại PA0 để xem đỉnh có bị cắt hay không.`,'Chương 3 mục 3.3.1.3, hình 3.7, công thức 3-8 đến 3-14.')
title(s,'Kênh dòng cần mức nền 1,65 V')
await photo(s,'07',48,118,648,550,'Sơ đồ khối dòng và mạch tạo mức nền')
label(s,'CT 1000:1  •  R2 = 150 Ω',723,143,510,65,31,true,teal)
label(s,'Với một lượt dây qua CT',723,232,500,50,25)
label(s,'1 A RMS ở sơ cấp\n1 mA RMS ở thứ cấp\n150 mV RMS trên R2',723,292,503,160,30,true,navy)
label(s,'Mức nền 1,65 V giữ cả hai nửa chu kỳ trong dải ADC 0–3,3 V khi biên độ đỉnh không quá 1,65 V.',723,485,505,165,26)
s=slide('04:00 – 05:20',`Kênh quang cũng dùng mức nền 1,65 vôn. Điểm khác là dòng từ photodiode nhỏ, thường ở mức microampe. Em dùng một nửa IC MCP6002 để tạo mạch chuyển dòng thành áp, gọi là TIA. Trên sơ đồ, R6 là điện trở hồi tiếp 10 kiloôm. Khi ánh sáng tăng, dòng quang tăng và điện áp đầu ra tăng theo.

Ví dụ, nếu dòng quang tăng thêm 10 microampe và tín hiệu biến thiên chậm, điện áp đầu ra tăng khoảng 100 milivôn. Tụ C15 mắc song song với R6 giúp hạn chế đáp ứng ở tần số cao.

Sau TIA, em đặt hai tầng lọc RC, mỗi tầng gồm điện trở một kiloôm và tụ 10 nanofara. Mục tiêu là giảm các đỉnh nhiễu có thể bị nhầm với xung sáng. Lọc mạnh cũng có thể làm giảm biên độ xung ngắn. Để đánh giá ảnh hưởng này, em sẽ chiếu cùng một xung LED và quan sát đồng thời đầu ra TIA với tín hiệu tại PA1 trên máy hiện sóng.`,'Chương 3 mục 3.3.1.4, hình 3.9 và bảng 3.1. Ví dụ 10 µA là phép tính theo R6.')
title(s,'Kênh quang chuyển dòng nhỏ thành điện áp')
await photo(s,'09',45,115,665,560,'Sơ đồ photodiode, TIA và hai tầng RC')
label(s,'MCP6002 và R6 = 10 kΩ',735,135,500,65,31,true,teal)
label(s,'Với tín hiệu biến thiên chậm, dòng quang tăng 10 µA làm điện áp tăng khoảng 100 mV.',735,211,491,164,27)
label(s,'Hai tầng lọc RC sau TIA',735,404,510,63,31,true,navy)
label(s,'Mỗi tầng dùng 1 kΩ và 10 nF. Đo trước và sau lọc để kiểm tra biên độ xung tại PA1.',735,473,492,161,27)
s=slide('05:20 – 06:30',`Đây là hai bo sau khi hàn lắp. Bên trái là Node. Nhóm em thiết kế PCB hai lớp trên Altium, kiểm tra luật thiết kế rồi xuất Gerber và tệp khoan để đặt gia công. Trên bo, đầu nối CT nằm bên trái, photodiode nằm ở góc dưới bên trái, còn cầu đấu RS-485 nằm bên phải. Với Gateway, nhóm lắp ESP32 và module MAX3485 trên bo đục lỗ để tiết kiệm chi phí.

Đến hết phần thiết kế phần cứng, nhóm đã hoàn thành hai bo. Kế hoạch đo kiểm bắt đầu bằng kiểm tra nguồn 3,3 vôn và mức nền 1,65 vôn. Sau đó, em sẽ cấp dòng tải mẫu, chiếu xung LED và kiểm tra hai đầu vào ADC. Cuối cùng, em sẽ đối chiếu bản tin trên máy tính với dữ liệu Node gửi. Cách kiểm tra này giúp em xác định lỗi nằm ở mạch đo hay đường truyền. Em cảm ơn anh chị đã lắng nghe.`,'Chương 3 mục 3.4, 3.5 và 3.6, hình 3.29 và 3.31.')
title(s,'Hai bo mạch sau khi hàn lắp')
await photo(s,'29',55,116,645,375,'Bo Node hai lớp đã hàn')
await photo(s,'31',755,116,433,375,'Gateway ESP32 và MAX3485 trên bo đục lỗ')
label(s,'Node • PCB hai lớp',55,498,645,54,27,true,navy,'center')
label(s,'Gateway • Bo đục lỗ',755,498,433,54,27,true,navy,'center')
label(s,'Kế hoạch đo kiểm',55,579,1170,50,27,true,teal)
label(s,'Kiểm tra nguồn và mức nền, đo hai kênh ADC rồi đối chiếu bản tin trên máy tính.',55,629,1172,58,26)
console.log(scripts)
const candidatePath=path.resolve(root,'candidate.pptx')
await (await PresentationFile.exportPptx(deck)).save(candidatePath)
for(let i=0;i<6;i++){
 const pic=await deck.render({slide:i})
 await fs.writeFile(root+'/s'+(i+1)+'.png',new Uint8Array(await pic.arrayBuffer()))
}
const toolsDir='C:/Users/Lenovo/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations/container_tools'
const result=await finalizePresentation({workspaceDir,candidatePath,finalPath:path.resolve('tmp/interview/output/updated.pptx'),pythonExecutable:'C:/Users/Lenovo/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:toolsDir+'/inspect_presentation_package_integrity.py',layoutValidatorPath:toolsDir+'/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],fontPolicy:{basis:'design',families:[font]},explicitTotalSlideCount:6,verifyArtifactToolImport:true,receiptPath:path.resolve(root,'validation2.json')})
console.log(result.status)

