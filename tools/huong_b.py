# -*- coding: utf-8 -*-
"""Nội dung Thi Hương – Bộ đề 2: bám sát 30 câu của đề "Ôn luyện vòng thi Hương – Bài tổng hợp".
Nội dung tự soạn (ca dao, tục ngữ, thành ngữ là của dân gian)."""

# C1 đọc đoạn trích – chi tiết: đoạn||câu hỏi||đúng||sai1;sai2;sai3
H1 = """Chú Sẻ con làm tổ trên mái hiên nhà em. Tổ nhỏ xíu, được kết bằng rơm khô và lông gà mềm mại. Sáng nào Sẻ con cũng ríu rít gọi em dậy đi học.||Đọc đoạn trích dưới đây và cho biết tổ của chú Sẻ con được kết bằng gì?||Rơm khô và lông gà||Lá khô và cành cây;Bùn đất và sỏi nhỏ;Giấy vụn và sợi chỉ
Ông nội em đã ngoài bảy mươi tuổi nhưng vẫn rất khỏe. Sáng nào ông cũng dậy sớm tưới vườn rau và cho đàn gà ăn. Ông bảo lao động giúp ông vui và khỏe hơn.||Đọc đoạn trích dưới đây và cho biết sáng nào ông nội cũng làm gì?||Tưới vườn rau và cho đàn gà ăn||Đi chợ và nấu cơm;Đọc báo và uống trà;Đưa em đến trường
Giờ ra chơi, Hà thấy một bạn lớp Một ngồi khóc ở góc sân. Hà đến hỏi thì biết bạn bị lạc mất chiếc mũ. Hà cùng bạn đi tìm và thấy chiếc mũ mắc trên bụi cây.||Đọc đoạn trích dưới đây và cho biết vì sao bạn lớp Một ngồi khóc?||Vì bạn bị lạc mất chiếc mũ||Vì bạn bị ngã đau;Vì bạn quên mang sách;Vì bạn bị các anh chị trêu
Mùa này, cả cánh đồng quê ngoại vàng óng. Các bác nông dân gặt lúa, bọn trẻ theo sau nhặt từng bông lúa rơi. Mùi rơm rạ thơm ngai ngái khắp đường làng.||Đọc đoạn trích dưới đây và cho biết bọn trẻ làm gì trên cánh đồng?||Nhặt từng bông lúa rơi||Thả diều trên bờ ruộng;Gặt lúa cùng các bác nông dân;Chăn trâu ngoài đê
Cô Mai là y tá ở trạm y tế xã. Ngày nào cô cũng đi khắp xóm hỏi thăm các cụ già và em bé. Ai ốm, cô đến tận nhà tiêm thuốc, dặn dò cẩn thận.||Đọc đoạn trích dưới đây và cho biết cô Mai làm nghề gì?||Y tá||Giáo viên;Thợ may;Bán hàng""".split("\n")

# C2 từ chỉ sự vật (bẫy cùng tiếng): đúng|sai1;sai2;sai3
H2 = """cái cày|cày cấy;cày bừa;cày ruộng
con cuốc|cuốc đất;cuốc xới;cuốc vườn
cái kéo|kéo co;kéo lưới;kéo xe
cái cưa|cưa gỗ;cưa cây;cưa xẻ
cái đục|đục đẽo;đục lỗ;đục khoét""".split("\n")

# C3 điền 2 từ chỉ hoạt động: câu (…) (…)|đúng|sai;sai;sai
H3 = """Sáng chủ nhật, mẹ (…) quần áo còn em thì (…) nhà.|giặt - quét|nấu - đá;ngủ - vẽ;hát - bơi
Trong giờ Thể dục, các bạn nam (…) bóng còn các bạn nữ (…) dây.|đá - nhảy|đọc - viết;tưới - quét;nấu - giặt
Ngoài vườn, ông (…) cây còn bà (…) cỏ.|tưới - nhổ|đọc - viết;bơi - lặn;hát - múa
Tối nay, chị Lan (…) bài còn em (…) truyện tranh.|học - đọc|quét - giặt;đá - nhảy;tưới - nhổ
Ngoài đồng, các bác nông dân (…) lúa còn bọn trẻ (…) diều.|gặt - thả|đọc - viết;giặt - lau;nấu - rửa""".split("\n")

# C4 từ chỉ hoạt động (bẫy cùng tiếng)
H4 = """nấu cơm|nồi cơm;mâm cơm;bát cơm
đan áo|áo len;áo bông;áo khoác
gói bánh|bánh chưng;bánh giầy;bánh cuốn
tưới cây|cây bàng;cây phượng;cây cau
vẽ tranh|bức tranh;khung tranh;tranh Đông Hồ""".split("\n")

# C5 tranh – từ chỉ sự vật: tranh|đúng|sai;sai;sai
H5 = """☀️⛵🐚🌊|mặt trời, con thuyền, vỏ ốc|mặt trời, con thuyền, con cua;mặt trăng, con thuyền, vỏ ốc;mặt trời, xe đạp, vỏ ốc
🏠🌳🐕🌻|ngôi nhà, cây xanh, con chó|ngôi nhà, cây xanh, con mèo;ngôi trường, cây xanh, con chó;ngôi nhà, dòng sông, con chó
🌙⭐🦉🌲|mặt trăng, ngôi sao, con cú|mặt trời, ngôi sao, con cú;mặt trăng, đám mây, con cú;mặt trăng, ngôi sao, con gà
🍎🍌🍇🧺|quả táo, quả chuối, chùm nho|quả táo, quả xoài, chùm nho;quả cam, quả chuối, chùm nho;quả táo, quả chuối, quả dứa
📚✏️🎒📏|quyển sách, bút chì, cặp sách|quyển sách, bút chì, hộp màu;tờ báo, bút chì, cặp sách;quyển sách, cục tẩy, cặp sách""".split("\n")

# C6 tranh – từ chỉ hoạt động
H6 = """🪁🏊🚴|thả diều, bơi lội, đạp xe|thả diều, chèo thuyền, đạp xe;nhảy dây, bơi lội, đạp xe;thả diều, bơi lội, đá cầu
🧹🍳🌱|quét nhà, nấu ăn, trồng cây|lau bàn, nấu ăn, trồng cây;quét nhà, rửa bát, trồng cây;quét nhà, nấu ăn, câu cá
📖✍️🎨|đọc sách, viết bài, vẽ tranh|xem ti vi, viết bài, vẽ tranh;đọc sách, viết bài, nặn đất;đọc sách, gấp giấy, vẽ tranh
⚽🏸🤸|đá bóng, đánh cầu lông, nhào lộn|đá bóng, đánh bóng bàn, nhào lộn;bơi lội, đánh cầu lông, nhào lộn;đá bóng, đánh cầu lông, chạy bộ
🎤💃🥁|hát, múa, đánh trống|hát, múa, thổi kèn;hát, vẽ, đánh trống;đọc thơ, múa, đánh trống""".split("\n")

# C7 mùa: đoạn|mùa
H7 = """Mưa phùn lất phất bay. Trên cành cây, những chồi non xanh mơn mởn nhú lên. Hoa đào nở hồng khắp các ngõ xóm.|mùa xuân
Ông mặt trời đỏ lửa từ sáng sớm. Trên cây, tiếng ve kêu râm ran không dứt. Sen trong đầm nở rộ, tỏa hương thơm ngát.|mùa hạ
Gió heo may thổi nhè nhẹ. Lá vàng rơi lả tả trên lối đi. Hương cốm mới thơm thoang thoảng khắp phố phường.|mùa thu
Gió bấc thổi từng cơn buốt giá. Cây bàng trước ngõ đã trụi hết lá. Bé Na mặc áo bông dày, quàng khăn kín cổ.|mùa đông
Nắng chói chang trải khắp sân trường. Hoa phượng nở đỏ rực trên những tán lá xanh. Học trò háo hức chuẩn bị nghỉ hè.|mùa hạ""".split("\n")

# C9 nhân vật được miêu tả thế nào: đoạn||câu hỏi||đúng||sai;sai;sai
H9 = """Bé Bông nhà bác Tư năm nay lên bốn. Bé có mái tóc tơ vàng hoe, đôi mắt đen láy. Gặp ai, Bông cũng khoanh tay, lễ phép chào.||Bé Bông trong đoạn trích được miêu tả là một em bé như thế nào?||Một em bé xinh xắn, lễ phép||Một em bé nghịch ngợm, hiếu động;Một em bé nhút nhát, ít nói;Một em bé mập mạp, ham ăn
Ông Năm năm nay đã ngoài tám mươi. Tóc ông bạc trắng như mây. Ông hay kể chuyện cổ tích và dạy lũ trẻ trong xóm gấp thuyền giấy.||Ông Năm trong đoạn trích được miêu tả là người như thế nào?||Một người ông hiền hậu, yêu trẻ||Một người ông khó tính, nghiêm khắc;Một người ông trẻ trung, nhanh nhẹn;Một người ông ít nói, lặng lẽ
Chú mèo Mun có bộ lông đen tuyền, mượt như nhung. Đôi mắt Mun tròn xoe, xanh biếc. Mun rất nhanh nhẹn, chỉ một cú vồ là bắt được chuột.||Chú mèo Mun trong đoạn trích được miêu tả như thế nào?||Đẹp và nhanh nhẹn||Lười biếng và ham ngủ;Gầy gò và chậm chạp;Hung dữ và hay cào cấu
Lan là lớp trưởng lớp em. Bạn học giỏi nhất lớp nhưng không bao giờ kiêu căng. Bạn nào chưa hiểu bài, Lan đều kiên nhẫn giảng lại.||Bạn Lan trong đoạn trích được miêu tả là người như thế nào?||Học giỏi, khiêm tốn và hay giúp đỡ bạn||Học giỏi nhưng kiêu căng;Hiền lành nhưng học chưa giỏi;Nghịch ngợm và hay nói chuyện
Chú gà trống nhà bà có cái mào đỏ chót. Bộ lông chú óng ánh, đôi chân vàng cứng cáp. Sáng nào chú cũng gáy vang gọi cả xóm thức dậy.||Chú gà trống trong đoạn trích được miêu tả như thế nào?||Đẹp, oai vệ và chăm chỉ||Nhút nhát và yếu ớt;Lười biếng và hay ngủ;Gầy gò và xấu xí""".split("\n")

# C10 / C12 tìm câu theo kiểu trong đoạn: kiểu|câu[t]|câu[t]|...
H10 = """d|Chủ nhật, Minh theo mẹ về quê ngoại.[h]|Quê ngoại Minh yên bình và thơ mộng.[d]|Bà ngoại ra tận ngõ đón hai mẹ con.[h]|Minh cùng các anh họ ra đồng thả diều.[h]|Cánh đồng lúa quê ngoại xanh mướt và thơm ngát.[d]
d|Đây là chú chó Vàng nhà em.[g]|Bộ lông chú mượt mà, óng ả.[d]|Mỗi tối, Vàng nằm canh trước cửa.[h]|Đôi tai của Vàng rất thính.[d]|Em thường dắt Vàng đi dạo quanh xóm.[h]
d|Mẹ em là công nhân nhà máy dệt.[g]|Sáng nào mẹ cũng dậy sớm nấu cơm cho cả nhà.[h]|Đôi bàn tay mẹ gầy gầy, xương xương.[d]|Tối về, mẹ kèm em học bài.[h]|Giọng nói của mẹ ngọt ngào, ấm áp.[d]
d|Hè này, lớp em đi tham quan vườn quốc gia.[h]|Khu rừng rộng mênh mông và rậm rạp.[d]|Cô hướng dẫn viên kể cho chúng em nghe về các loài cây.[h]|Chúng em được ngắm những chú khỉ chuyền cành.[h]|Không khí trong rừng mát mẻ, trong lành.[d]
d|Bạn Tú là bạn cùng bàn của em.[g]|Tú rất vui tính và hài hước.[d]|Giờ ra chơi, Tú hay rủ em chơi cờ vua.[h]|Chữ viết của Tú tròn trịa và đều tăm tắp.[d]|Tú thường giúp em giải những bài toán khó.[h]""".split("\n")
H12 = """g|Minh Anh là em gái của tôi.[g]|Hằng ngày, em cùng mẹ đến lớp mẫu giáo.[h]|Đôi má Minh Anh hồng hào, bầu bĩnh.[d]|Bố của chúng tôi là kĩ sư xây dựng.[g]|Tối nào bố cũng đọc truyện cho hai anh em nghe.[h]
g|Hùng là bạn thân nhất của em.[g]|Sáng nào Hùng cũng sang rủ em đi học.[h]|Bố Hùng là chú công an phường.[g]|Chú luôn vui vẻ và tận tình với mọi người.[d]|Cuối tuần, chú dạy hai đứa em bơi.[h]
g|Sân trường em rộng và thoáng mát.[d]|Cô Hoa là giáo viên chủ nhiệm lớp em.[g]|Cô dạy chúng em đọc, viết và hát.[h]|Bạn Ngọc là lớp trưởng của lớp.[g]|Ngọc luôn giúp đỡ các bạn trong học tập.[h]
g|Ông em là một bác sĩ đã về hưu.[g]|Mái tóc ông bạc phơ như cước.[d]|Chiều chiều, ông chăm sóc mấy chậu lan.[h]|Lan hồ điệp là loài hoa ông yêu nhất.[g]|Những bông lan tím biếc và thơm dịu.[d]
g|Đây là chiếc xe đạp bố mua tặng em.[g]|Chiếc xe màu xanh lam, có giỏ ở phía trước.[d]|Sáng sáng, em đạp xe đến trường.[h]|Xe đạp là người bạn đồng hành của em.[g]|Cuối tuần, em lau chùi xe sạch sẽ.[h]""".split("\n")

# C13 câu đố: câu đố (dòng cách nhau " / ")|đúng|sai;sai;sai
H13 = """Con gì lông trắng như bông / Hiền lành ăn cỏ trên đồng chiều hôm / Người ta xén lông dệt len / Áo ấm mùa đông là nhờ có nó?|con cừu|con thỏ;con mèo;con gà
Có răng mà chẳng có mồm / Nhai gỗ sồn sột, nhai cơm thì đừng?|cái cưa|cái kéo;cái lược;cái bừa
Mình tròn mặt sáng / Ban đêm mới chơi / Treo giữa bầu trời / Soi đường bé đi?|mặt trăng|mặt trời;ngôi sao;bóng đèn
Con gì nhỏ xíu / Chăm chỉ suốt ngày / Tha mồi về tổ / Xếp hàng thẳng ngay?|con kiến|con ong;con ve;con bướm
Không chân mà đến trường / Nằm trên lưng bé mãi / Bụng chứa đầy sách vở / Là cái gì đây?|cái cặp sách|đôi giày;chiếc mũ;hộp bút""".split("\n")

# C14 / C15 câu văn tả đúng bức tranh: tranh|đúng|sai;sai;sai
H14 = """👨‍🌾🐃🌾|Bác nông dân dắt trâu ra đồng cày ruộng.|Bác nông dân ngồi câu cá bên bờ sông.;Bác nông dân cưỡi ngựa đi chợ.;Bác nông dân lái máy cày trên cánh đồng.
👧💧🌻|Bạn nhỏ đang tưới nước cho những bông hoa hướng dương.|Bạn nhỏ đang hái những bông hoa hồng.;Bạn nhỏ ngồi đọc sách dưới gốc cây.;Bạn nhỏ đang tắm mưa ngoài sân.
🌧️☂️🚸|Hai bạn nhỏ che ô đi học dưới trời mưa.|Hai bạn nhỏ thả diều dưới trời nắng.;Hai bạn nhỏ tắm biển cùng bố mẹ.;Hai bạn nhỏ ngồi học trong lớp.
🐔🐣🌾|Gà mẹ dẫn đàn gà con đi kiếm mồi.|Gà trống đứng trên đống rơm gáy vang.;Đàn vịt con bơi lội dưới ao.;Chú chim sẻ đang làm tổ trên cây.
🌕🏮👧👦|Các bạn nhỏ rước đèn lồng dưới ánh trăng rằm.|Các bạn nhỏ đốt pháo hoa đón năm mới.;Các bạn nhỏ chơi kéo co giữa trưa hè.;Các bạn nhỏ cắm trại bên bờ suối.
🏖️🏰👦|Cậu bé đang xây lâu đài cát trên bãi biển.|Cậu bé đang trượt tuyết trên núi.;Cậu bé đang bơi trong bể bơi.;Cậu bé đang đá bóng trên sân cỏ.
👵📖🧒|Bà đang kể chuyện cổ tích cho cháu nghe.|Bà đang dắt cháu đi chợ.;Bà đang nấu cơm trong bếp.;Bà đang tưới rau ngoài vườn.
👴🎣🐟|Ông ngồi câu cá bên bờ hồ.|Ông đang chèo thuyền giữa biển.;Ông đang chăn trâu trên đồi.;Ông đang trồng cây trong vườn.
🍂🍁🌬️|Gió thổi, những chiếc lá vàng rơi xào xạc.|Những bông tuyết trắng rơi phủ kín mặt đất.;Hoa đào nở hồng rực trong nắng xuân.;Mưa rào trút xuống ào ào giữa trưa hè.
🐝🌸🌼|Đàn ong bay rập rờn hút mật trên những bông hoa.|Đàn bướm đậu trên cành cây khô.;Đàn chim bay về tổ khi chiều xuống.;Đàn kiến tha mồi về tổ.""".split("\n")

# C16 điền vần: vần1|vần2|từ1|từ2  ({...} là phần cần điền)
H16 = """an|ang|lan c{an}|kh{ang} trang
en|eng|hoa s{en}|xà b{eng}
in|inh|x{in} lỗi|học s{inh}
ôn|ông|th{ôn} xóm|b{ông} hoa
uôn|uông|b{uôn} làng|ch{uông} gió""".split("\n")

# C17 / C18 điền tiếng theo tranh: tranh|a|b|câu có {..}
H17 = """🧒🍋🖼️|chanh|tranh|Em ngồi uống nước {chanh} và ngắm bức {tranh} treo trên tường.
🎂👧🎉|sinh|xinh|Hôm nay là {sinh} nhật bạn Mai, bạn mặc chiếc váy thật {xinh}.
🐿️🌰🍂|dành|giành|Chú sóc nhặt hạt dẻ để {dành} cho mùa đông, không {giành} phần của bạn.
🌕🕷️🪟|trăng|chăng|Đêm rằm, {trăng} sáng vằng vặc, chú nhện {chăng} tơ bên khung cửa sổ.
🌊⛵🐟|lặng|nặng|Mặt biển {lặng} sóng, con thuyền chở {nặng} cá trở về.
👩🛵👧|chở|trở|Mẹ {chở} em đến trường rồi {trở} về nhà.
🌫️🏔️|sa|xa|Sương mù {sa} xuống phủ kín những ngọn núi {xa}.
🧚🏘️|nàng|làng|Cô {nàng} tiên bay qua ngôi {làng} nhỏ.
🪷🌿|sen|xen|Hoa {sen} nở {xen} giữa những chiếc lá xanh.
👵🍲🍃|xương|sương|Bà hầm {xương} nấu canh, ngoài vườn {sương} sớm còn đọng trên lá.""".split("\n")

# C19 / C20 điền dấu câu vào hội thoại
H19 = """Tan học về{,} Nam reo lên{:}
- Mẹ ơi{,} con được điểm mười môn Toán ạ{!}
Mẹ ôm Nam vào lòng{:}
- Con trai mẹ giỏi quá{!}
---
Thấy Hoa ngồi buồn{,} Mai hỏi{:}
- Sao cậu buồn thế{?}
Hoa đáp{:}
- Tớ làm mất chiếc bút mẹ mua cho{.}
---
Sáng chủ nhật{,} bố gọi Minh{:}
- Minh ơi{,} dậy tập thể dục với bố nào{!}
Minh dụi mắt đáp{:}
- Vâng ạ{,} con dậy ngay đây{!}
---
Bé Bi chỉ lên trời hỏi ông{:}
- Ông ơi{,} sao ông mặt trời lại đỏ thế ạ{?}
Ông cười hiền{:}
- Vì trời sắp tối rồi cháu ạ{.}
---
Cô giáo bước vào lớp{,} cả lớp đứng dậy chào{:}
- Chúng em chào cô ạ{!}
Cô mỉm cười{:}
- Cô chào các em{!} Các em ngồi xuống đi{.}
---
Giờ ra chơi{,} Lan rủ Huệ{:}
- Mình cùng nhảy dây nhé{!}
Huệ vui vẻ đáp{:}
- Ừ{,} đi thôi{!}
---
Nam bưng cốc nước đến bên bà{:}
- Bà uống nước đi ạ{!}
Bà xoa đầu Nam{:}
- Cháu bà ngoan quá{!} Bà cảm ơn cháu nhé{!}
---
Thấy Tuấn đến muộn{,} cô hỏi{:}
- Sao hôm nay em đến muộn thế{?}
Tuấn lễ phép thưa{:}
- Thưa cô{,} xe đạp của em bị hỏng ạ{.}
---
Ngoài vườn{,} Hà gọi to{:}
- Mẹ ơi{,} cây hoa hồng nở rồi{!}
Mẹ chạy ra{,} vui vẻ nói{:}
- Ôi{,} hoa đẹp quá{!}
---
Bố hỏi Linh{:}
- Con thích con vật nào nhất{?}
Linh nghĩ một lúc rồi đáp{:}
- Con thích chú chó con nhất ạ{.}""".split("\n---\n")

# C21 điền số: kiểu|câu có [h:..]/[d:..]
H21 = """d|Quả bóng bay [d:đỏ] và [d:tròn] bay lên trời.
h|Bạn Hà [h:đọc] sách, còn bạn Lan [h:vẽ] tranh.
d|Chú mèo con có bộ lông [d:trắng], [d:mềm] và [d:mượt].
h|Các bạn [h:chạy], [h:nhảy] và [h:hát] vang sân trường.
d|Dòng sông quê em [d:dài] và [d:rộng].""".split("\n")

# C24 ghép hai vế tạo từ: nhóm|a b;c d;e f
H24 = """đồ dùng học tập|hộp bút;thước kẻ;bảng con
con vật|cá heo;sư tử;chim sẻ
loại quả|thanh long;măng cụt;chôm chôm
phương tiện giao thông|máy bay;ô tô;xe đạp
nghề nghiệp|kĩ sư;y tá;nông dân""".split("\n")

# C27 / C28 ghép tạo câu giới thiệu: chủ ngữ|vị ngữ;chủ ngữ|vị ngữ;...
H27 = """Cái chổi|là đồ dùng để quét nhà.;Cái kéo|là đồ dùng để cắt giấy, cắt vải.;Cái quạt|là đồ dùng làm mát khi trời nóng.
Chú công an|là người giữ gìn trật tự, an toàn cho mọi người.;Bác nông dân|là người trồng lúa, trồng rau.;Cô thợ may|là người may những bộ quần áo đẹp.
Con trâu|là con vật giúp nhà nông kéo cày.;Con mèo|là con vật bắt chuột rất giỏi.;Con gà trống|là con vật gáy vang mỗi sáng.
Hà Nội|là thủ đô của nước Việt Nam.;Vịnh Hạ Long|là cảnh đẹp nổi tiếng của tỉnh Quảng Ninh.;Bánh chưng|là món ăn truyền thống ngày Tết.
Cục tẩy|là đồ dùng để xóa vết bút chì.;Thước kẻ|là đồ dùng để kẻ đường thẳng.;Cái cặp|là đồ dùng để đựng sách vở.
Bác sĩ thú y|là người chữa bệnh cho các con vật.;Chú phi công|là người lái máy bay.;Bác thợ xây|là người xây những ngôi nhà cao tầng.
Hoa sen|là loài hoa mọc trong đầm, tỏa hương thơm ngát.;Hoa mai|là loài hoa nở vàng rực ngày Tết ở miền Nam.;Hoa hướng dương|là loài hoa luôn hướng về phía mặt trời.
Tết Trung thu|là ngày hội của thiếu nhi vào rằm tháng Tám.;Ngày 20 tháng 11|là Ngày Nhà giáo Việt Nam.;Tết Nguyên đán|là ngày Tết cổ truyền lớn nhất của dân tộc.
Máy giặt|là đồ dùng để giặt quần áo.;Bàn là|là đồ dùng để là phẳng quần áo.;Nồi cơm điện|là đồ dùng để nấu cơm.
Con ong|là con vật chăm chỉ hút mật hoa.;Con kiến|là con vật nhỏ bé nhưng rất đoàn kết.;Cá heo|là con vật thông minh sống ở biển.""".split("\n")

# C29 ghép tạo câu nêu đặc điểm
H29 = """Bầu trời mùa thu|trong xanh, cao vời vợi.;Cánh đồng lúa chín|vàng óng như tấm thảm.;Dòng sông quê em|hiền hòa, uốn lượn.
Đôi mắt chú mèo|tròn xoe, xanh biếc.;Bộ lông chú gà trống|óng ánh nhiều màu.;Cái đuôi chú sóc|to và xù như cây chổi.
Giọng hát của chị|trong trẻo, ngọt ngào.;Mái tóc của ông|bạc trắng như cước.;Đôi bàn tay em bé|nhỏ xíu, mũm mĩm.
Quả dưa hấu|ruột đỏ, ngọt lịm.;Quả chanh|xanh mướt, chua lè.;Quả chuối chín|vàng ươm, thơm phức.
Ngôi trường em|khang trang, sạch đẹp.;Cây bàng sân trường|xanh tốt, tỏa bóng mát.;Lớp học của em|sáng sủa, ngăn nắp.""".split("\n")

# C30 ghép tạo thành ngữ (mỗi đề 3 thành ngữ)
H30 = """Chân cứng|đá mềm;Mưa thuận|gió hòa;Đồng cam|cộng khổ
Một nắng|hai sương;Tre già|măng mọc;Thức khuya|dậy sớm
Mình đồng|da sắt;Sức dài|vai rộng;Ăn ngay|nói thẳng
Đầu tắt|mặt tối;Trên kính|dưới nhường;Lá lành|đùm lá rách
Nhanh như|cắt;Chậm như|rùa;Khỏe như|voi""".split("\n")
