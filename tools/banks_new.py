# -*- coding: utf-8 -*-
"""Nội dung mới cho Bộ đề 2 (ghi đè các ngân hàng cố định trong banks.py)."""

SENTENCES = """Bé Na tưới nước cho cây hoa hồng.
Ông em thích đọc báo vào buổi sáng.
Chú mèo mướp nằm ngủ trên chiếc ghế.
Cả lớp em đi tham quan Lăng Bác.
Mẹ mua cho em một đôi giày mới.
Đàn vịt con bơi lội tung tăng dưới ao.
Bà kể cho chúng em nghe chuyện cổ tích.
Em giúp mẹ nhặt rau trong bếp.
Những cánh diều bay cao trên bầu trời xanh.
Bạn Minh là học sinh chăm ngoan của lớp em.
Cây bàng trước cổng trường đã ra lá mới.
Chúng em xếp hàng ngay ngắn trước khi vào lớp.
Bố dạy em cách gấp thuyền giấy.
Mùa hè, em được về quê thăm ông bà.
Chú chim sơn ca hót líu lo trên cành.
Em luôn giữ gìn sách vở sạch đẹp.
Thư viện trường em có rất nhiều sách hay.
Mặt trời mọc ở đằng đông.
Chị gái em đang tập đàn trong phòng.
Những bông hoa cúc vàng nở rộ trong vườn.
Cô giáo khen bạn Lan viết chữ đẹp.
Em và bạn cùng nhau chơi đá cầu.
Bác nông dân đang cày ruộng ngoài đồng.
Con đường đến trường rợp bóng cây xanh.
Hôm nay là sinh nhật của em gái tôi.
Đêm nay, bầu trời đầy sao lấp lánh.
Em rửa tay sạch sẽ trước khi ăn cơm.
Chú bộ đội canh gác ngày đêm nơi biên giới.
Gà mẹ dẫn đàn gà con đi kiếm mồi.
Quê ngoại em có cánh đồng lúa rộng mênh mông.
Bạn Hà cho em mượn chiếc bút chì màu.
Mỗi buổi sáng, em tập thể dục cùng bố.
Chiếc cặp sách mới của em màu xanh.
Cả nhà em cùng nhau gói bánh chưng ngày Tết.
Những giọt sương long lanh đọng trên lá.
Em yêu quý thầy cô và bạn bè.
Chú cún con vẫy đuôi mừng em đi học về.
Vườn nhà bà có nhiều cây ăn quả.
Mẹ em là bác sĩ ở bệnh viện tỉnh.
Sân trường em rộng và có nhiều cây bóng mát.
Chúng em trồng cây xanh để bảo vệ môi trường.
Hồ Gươm là một cảnh đẹp của thủ đô Hà Nội.
Em cất đồ chơi gọn gàng sau khi chơi xong.
Dòng sông quê em hiền hòa và trong xanh.
Ông mặt trời tỏa nắng ấm khắp nơi.
Bạn Nam chạy nhanh nhất trong cuộc thi.
Mùa thu, lá vàng rơi đầy trên lối đi.
Em chào bác bảo vệ khi vào cổng trường.
Những chú ong chăm chỉ đi hút mật hoa.
Tết Trung thu, em được rước đèn ông sao.""".split("\n")

LETTER_WORDS = {
    "nghề nghiệp": "thợ cắt tóc|lái xe|nhà báo|ngư dân|thợ hàn|dược sĩ|kiến trúc sư",
    "đồ dùng gia đình": "nồi cơm|bát đĩa|ấm chén|tủ lạnh|quạt trần|cái chổi|giường|bàn là|máy giặt",
    "loại quả": "xoài|nhãn|vải|mít|chôm chôm|măng cụt|thanh long|đu đủ|dứa|bưởi",
    "phương tiện giao thông": "xe máy|ô tô|tàu hỏa|máy bay|thuyền|xe buýt|tàu thủy|xe cứu hỏa",
    "con vật": "hươu cao cổ|chim cánh cụt|lạc đà|ngựa vằn|tê giác|cá sấu|đà điểu",
    "hiện tượng thời tiết": "mưa phùn|sấm sét|cầu vồng|gió mùa|sương muối|bão|nắng",
    "bộ phận cơ thể": "bàn tay|đôi mắt|cái mũi|mái tóc|đầu gối|bàn chân",
}

VERSES = """CD|Anh em nào phải người xa, / Cùng chung bác mẹ, một nhà cùng thân. / Yêu nhau như thể tay chân, / Anh em hòa thuận hai thân vui vầy.
CD|Đường vô xứ Nghệ quanh quanh, / Non xanh nước biếc như tranh họa đồ.
CD|Gió đưa cành trúc la đà, / Tiếng chuông Trấn Vũ, canh gà Thọ Xương.
CD|Rủ nhau xem cảnh Kiếm Hồ, / Xem cầu Thê Húc, xem chùa Ngọc Sơn.
CD|Trong đầm gì đẹp bằng sen, / Lá xanh bông trắng lại chen nhị vàng. / Nhị vàng bông trắng lá xanh, / Gần bùn mà chẳng hôi tanh mùi bùn.
CD|Một cây làm chẳng nên non, / Ba cây chụm lại nên hòn núi cao.
CD|Nhiễu điều phủ lấy giá gương, / Người trong một nước phải thương nhau cùng.
CD|Ngó lên nuộc lạt mái nhà, / Bao nhiêu nuộc lạt nhớ ông bà bấy nhiêu.
CD|Tháp Mười đẹp nhất bông sen, / Việt Nam đẹp nhất có tên Bác Hồ.
CD|Muốn sang thì bắc cầu kiều, / Muốn con hay chữ thì yêu lấy thầy.
CD|Đố ai đếm được lá rừng, / Đố ai đếm được mấy tầng trời cao.
DD|Dung dăng dung dẻ, / Dắt trẻ đi chơi, / Đến ngõ nhà trời, / Lạy cậu lạy mợ.
DD|Tập tầm vông, / Tay không tay có, / Tập tầm vó, / Tay có tay không.
DD|Nu na nu nống, / Cái bống nằm trong, / Con ong nằm ngoài, / Củ khoai chấm mật.
DD|Kéo cưa lừa xẻ, / Ông thợ nào khỏe, / Về ăn cơm vua, / Ông thợ nào thua, / Về bú tí mẹ.
TH|Sáng nay em đến trường, / Nắng vàng trải con đường, / Chim hót trên cành biếc, / Chào em bé dễ thương.
TH|Mẹ ơi con đã lớn, / Biết quét nhà nhặt rau, / Biết xếp chăn gọn gàng, / Mẹ vui cười thật lâu.
TH|Ông trăng tròn vành vạnh, / Treo trên ngọn tre xanh, / Rọi sáng khắp sân nhà, / Cho em chơi loanh quanh.
TH|Cây bàng đứng sân trường, / Tỏa bóng mát yêu thương, / Mùa hè xanh lá biếc, / Che nắng cho bạn đường.
TH|Đàn gà con lông vàng, / Theo mẹ đi nhịp nhàng, / Mổ thóc rơi ngoài ngõ, / Chiếp chiếp gọi rộn ràng.
TH|Mưa rơi tí tách tách, / Trên mái ngói nhà em, / Cây cối reo vui vẻ, / Uống mưa xanh mượt thêm.
TH|Cô giáo như mẹ hiền, / Dạy em từng nét chữ, / Ân cần và dịu dàng, / Em yêu cô vô cùng.
TH|Chú mèo lười ham ngủ, / Nằm cuộn tròn bên hiên, / Mặc chuột chạy đầy nhà, / Mèo vẫn ngủ ngon yên.
TH|Mùa xuân hoa đua nở, / Én bay lượn từng đàn, / Cành đào khoe sắc thắm, / Cả xóm làng hân hoan.
TH|Bà em tóc bạc phơ, / Kể chuyện ngày xửa xưa, / Em ngồi nghe say mê, / Ngoài hiên trời đổ mưa.""".split("\n")

PARAGRAPHS = """Buổi sáng, em thức dậy lúc sáu giờ.|Em gấp chăn màn gọn gàng rồi đi đánh răng, rửa mặt.|Sau đó, em ăn sáng cùng cả nhà.|Ăn xong, em mặc đồng phục và chuẩn bị sách vở.|Cuối cùng, bố đưa em đến trường.
Chủ nhật, em giúp mẹ làm món trứng rán.|Đầu tiên, em đập trứng vào bát.|Tiếp theo, em cho thêm chút hành và đánh đều.|Mẹ đổ trứng vào chảo nóng và rán vàng.|Bữa trưa hôm ấy, cả nhà khen món trứng rất ngon.
Lớp em có một bể cá nhỏ.|Trong bể có những chú cá vàng bơi lội tung tăng.|Mỗi ngày, bạn trực nhật cho cá ăn.|Cuối tuần, cô giáo cùng chúng em thay nước cho bể.|Ai cũng yêu quý những chú cá nhỏ.
Mùa xuân đã về trên quê em.|Cây cối đâm chồi nảy lộc xanh tươi.|Những bông hoa đào, hoa mai khoe sắc thắm.|Chim én bay lượn khắp bầu trời.|Mọi người náo nức chuẩn bị đón Tết.
Em có một chú chó tên là Lu.|Lu có bộ lông màu vàng óng.|Mỗi khi em đi học về, Lu chạy ra vẫy đuôi mừng rỡ.|Em thường dắt Lu đi dạo vào buổi chiều.|Em coi Lu như một người bạn thân.
Trời bỗng nổi gió.|Mây đen kéo đến kín bầu trời.|Rồi những hạt mưa to bắt đầu rơi xuống.|Mưa mỗi lúc một nặng hạt.|Một lúc sau, mưa tạnh, cầu vồng hiện ra rực rỡ.
Tối nào em cũng học bài ở góc học tập.|Trước tiên, em làm bài tập toán.|Sau đó, em đọc lại bài tiếng Việt.|Học xong, em sắp xếp sách vở cho ngày mai.|Rồi em đi ngủ thật sớm.
Cuối tuần, cả nhà em đi biển.|Bãi biển đông vui và đầy nắng.|Em cùng bố xây một lâu đài cát thật to.|Mẹ dẫn em ra tắm biển, sóng vỗ rì rào.|Chiều về, em vẫn còn tiếc mãi.
Bà em năm nay đã gần tám mươi tuổi.|Tóc bà bạc trắng như cước.|Mỗi tối, bà thường kể chuyện cổ tích cho em nghe.|Giọng bà ấm áp và hiền hậu.|Em rất yêu quý bà.
Hôm nay, trường em tổ chức Hội khỏe Phù Đổng.|Sân trường được trang trí cờ hoa rực rỡ.|Các bạn thi chạy, nhảy dây và kéo co.|Lớp em giành giải nhất môn kéo co.|Cả lớp reo hò vui sướng.
Sáng nay, mẹ dẫn em đi chợ.|Chợ có rất nhiều rau xanh và hoa quả.|Mẹ mua cá, thịt và một bó rau muống.|Em xách giỏ giúp mẹ về nhà.
Em tự giặt chiếc khăn mặt của mình.|Đầu tiên, em ngâm khăn vào chậu nước.|Tiếp theo, em xát xà phòng và vò thật kĩ.|Cuối cùng, em giũ sạch và phơi khăn lên dây.
Chú gà trống nhà em rất đẹp.|Chú có cái mào đỏ chót.|Bộ lông chú óng ánh nhiều màu.|Sáng nào chú cũng gáy vang để đánh thức cả nhà.
Mùa hè đến rồi.|Hoa phượng nở đỏ rực sân trường.|Tiếng ve kêu râm ran suốt ngày.|Chúng em háo hức chờ được nghỉ hè.
Ngày 20 tháng 11, lớp em làm thiệp tặng cô.|Đầu tiên, chúng em cắt giấy màu thành hình bông hoa.|Sau đó, chúng em dán hoa lên tấm thiệp.|Mỗi bạn viết một lời chúc thật hay.|Cô giáo cảm động khi nhận được món quà.
Bé Bi đang tập đi xe đạp.|Lúc đầu, Bi bị ngã mấy lần.|Bố luôn ở bên giữ xe và động viên Bi.|Dần dần, Bi đã giữ được thăng bằng.|Cuối cùng, Bi tự đạp được một vòng quanh sân.
Nhà em có một mảnh vườn nhỏ.|Bố trồng rau cải và rau muống.|Mẹ trồng thêm mấy khóm hoa hồng.|Chiều nào em cũng ra vườn tưới nước.
Tết đến, nhà nhà đều dọn dẹp sạch sẽ.|Bố treo câu đối đỏ ở cửa.|Mẹ bày mâm ngũ quả lên bàn thờ.|Sáng mùng một, em mặc quần áo mới đi chúc Tết ông bà.|Ông bà mừng tuổi em một bao lì xì đỏ.
Chiếc bút máy là quà sinh nhật bố tặng em.|Bút có thân màu xanh, nắp màu bạc.|Ngòi bút viết rất trơn và đều.|Em luôn giữ gìn bút cẩn thận.
Trời tối dần.|Ông mặt trời đã lặn sau rặng tre.|Những ngôi sao bắt đầu lấp lánh.|Cả nhà quây quần bên mâm cơm tối.""".split("\n")

STORIES = """Cáo mời Cò đến nhà ăn cơm.|Cáo đổ súp ra một cái đĩa nông, Cò mỏ dài không ăn được.|Hôm sau, Cò mời Cáo đến nhà mình.|Cò đựng thức ăn trong một chiếc bình cổ cao.|Cáo không ăn được, đành bỏ về và hiểu ra lỗi của mình.
Một cậu bé chăn cừu nghĩ ra trò lừa mọi người.|Cậu kêu to “Sói đến!”, dân làng vội chạy tới giúp.|Thấy mọi người bị lừa, cậu cười khoái chí.|Mấy hôm sau, sói đến thật, cậu kêu cứu nhưng không ai tin nữa.|Đàn cừu bị sói ăn thịt, cậu bé hối hận vô cùng.
Một chú quạ khát nước tìm thấy một cái bình.|Nước trong bình ít quá, quạ không uống được.|Quạ liền nghĩ ra một cách.|Nó gắp từng viên sỏi bỏ vào bình.|Nước dâng dần lên và quạ uống được nước.
Một chú chuột nhắt chạy qua người Sư Tử đang ngủ.|Sư Tử tỉnh dậy, tóm được chuột nhưng rồi tha cho nó.|Ít lâu sau, Sư Tử bị mắc vào lưới của thợ săn.|Chuột nghe tiếng gầm liền chạy đến gặm đứt lưới.|Sư Tử được cứu và cảm ơn chuột nhỏ.
Người cha thấy các con hay cãi nhau nên rất buồn.|Ông đưa cho các con một bó đũa và bảo bẻ gãy.|Không ai bẻ gãy được cả bó đũa.|Người cha cởi bó ra, bẻ từng chiếc một cách dễ dàng.|Các con hiểu rằng anh em phải đoàn kết thì mới mạnh.
Mùa hè, Ve Sầu suốt ngày ca hát.|Trong khi đó, Kiến chăm chỉ tha mồi về tổ.|Mùa đông đến, trời rét buốt và không còn thức ăn.|Ve Sầu đói lả phải đến xin Kiến giúp đỡ.|Từ đó, Ve Sầu hiểu rằng phải biết chăm chỉ lao động.
Hai người bạn cùng đi qua khu rừng.|Bỗng một con gấu xuất hiện.|Một người vội trèo lên cây, bỏ mặc bạn mình.|Người kia nằm im giả chết, gấu ngửi một lúc rồi bỏ đi.|Từ đó, anh ấy hiểu ai mới là bạn thật sự.
Sắp đến sinh nhật mẹ, Thỏ Con muốn có một món quà tặng mẹ.|Thỏ Con vào rừng hái những bông hoa đẹp nhất.|Trên đường về, Thỏ gặp Sóc bị lạc nên dừng lại giúp Sóc tìm nhà.|Về đến nhà thì trời đã tối, hoa cũng héo bớt.|Nghe Thỏ kể chuyện, mẹ ôm Thỏ và nói đó là món quà quý nhất.
Bác nông dân trồng một cây táo nhỏ.|Ngày ngày, bác chăm chỉ tưới nước, bón phân.|Cây táo lớn dần và ra hoa trắng muốt.|Mùa thu, cây trĩu những quả táo chín đỏ.|Bác hái táo chia cho cả xóm cùng ăn.
Trên đường đi học, Nam nhặt được một chiếc ví.|Trong ví có tiền và giấy tờ của một bác nào đó.|Nam mang chiếc ví đến nhờ cô giáo trả lại.|Cô giáo tìm được người đánh rơi ví.|Bác ấy cảm ơn Nam và khen em là cậu bé thật thà.""".split("\n")

CT_TRIPLES = """sẵn|sàng;xinh|đẹp;sung|sướng
trăng|tròn;chim|chóc;trò|chơi
lung|linh;nồi|niêu;lo|lắng
rộng|rãi;dũng|cảm;giúp|đỡ
gồ|ghề;kiên|trì;ngăn|nắp
siêng|năng;xa|xôi;sạch|sẽ
trung|thu;chăm|sóc;trật|tự
nắng|nóng;lặng|lẽ;nết|na
ngoan|ngoãn;nghỉ|ngơi;ngạc|nhiên
reo|hò;dặn|dò;giọt|sương
dòng|sông;ruộng|lúa;giấy|bút
xôn|xao;sáng|sủa;xanh|ngắt""".split("\n")

DEFS = {
    ("en", "eng"): ["kèn|nhạc cụ thổi bằng hơi, phát ra tiếng to và vang",
                    "chen|lách qua chỗ đông người để lên trước",
                    "rèn|nung kim loại cho nóng đỏ rồi đập thành dao, cuốc",
                    "đen|màu của than, của mực tàu",
                    "hẹn|nói trước với nhau về việc sẽ gặp hoặc sẽ làm"],
    ("an", "ang"): ["đàn|nhạc cụ có dây hoặc phím, dùng để chơi nhạc",
                    "bạn|người cùng học, cùng chơi thân thiết với mình",
                    "làng|nơi nhiều gia đình cùng sinh sống ở nông thôn",
                    "vàng|màu của hoa cúc, của lúa chín",
                    "than|chất màu đen, đốt lên để đun nấu",
                    "bàng|cây có lá to, rụng lá vào mùa đông, thường trồng ở sân trường"],
    ("s", "x"): ["sữa|chất lỏng màu trắng, dùng làm đồ uống bổ dưỡng",
                 "xôi|món ăn làm từ gạo nếp đồ chín",
                 "sóng|nước biển dâng lên hạ xuống liên tục",
                 "xe|phương tiện có bánh, dùng để đi lại, chở hàng",
                 "sân|khoảng đất trống bằng phẳng trước nhà"],
    ("l", "n"): ["lửa|ánh sáng và hơi nóng phát ra khi đốt cháy",
                 "nón|đồ đội đầu làm bằng lá, có hình chóp",
                 "lúa|cây trồng cho ra hạt gạo",
                 "nắng|ánh sáng của mặt trời chiếu xuống",
                 "núi|vùng đất nhô cao lên rất nhiều so với xung quanh"],
    ("ch", "tr"): ["chổi|đồ dùng để quét nhà",
                   "trống|nhạc cụ bịt da, đánh vào phát ra tiếng tùng tùng",
                   "chim|con vật có lông vũ, có cánh, biết bay",
                   "trâu|con vật to khỏe, sừng cong, giúp nhà nông kéo cày",
                   "chanh|quả có vị chua, dùng để pha nước uống",
                   "tre|cây thân có nhiều đốt, mọc thành bụi quanh làng"],
}

READING = """Sáng nào ông em cũng dậy sớm tập thể dục. Ông đi bộ quanh hồ rồi về tưới cây. Ông bảo tập thể dục giúp người khỏe mạnh.||Theo ông, tập thể dục có ích lợi gì?||Giúp người khỏe mạnh;Giúp cây mau lớn;Giúp hồ sạch đẹp;Giúp ông dậy muộn||0||Ông bảo: tập thể dục giúp người khỏe mạnh.
Chú Mèo Mun rất lười. Mẹ bảo Mun đi bắt chuột, Mun chỉ nằm ngủ. Đến tối, chuột cắn thủng cả bao gạo trong bếp. Mun xấu hổ lắm.||Vì sao Mèo Mun xấu hổ?||Vì Mun bị ốm;Vì Mun lười, để chuột cắn thủng bao gạo;Vì Mun làm đổ gạo;Vì Mun đi chơi về muộn||1||Mun lười không đi bắt chuột nên chuột cắn thủng bao gạo, vì thế Mun xấu hổ.
Bạn Hoa và bạn Lan ngồi cùng bàn. Hôm Lan quên bút, Hoa cho Lan mượn bút của mình. Lan cảm ơn Hoa và hứa sẽ giúp đỡ bạn.||Bạn Hoa đã làm gì khi Lan quên bút?||Trêu Lan;Báo cô giáo;Cho Lan mượn bút;Mua bút mới cho Lan||2||Hoa đã cho Lan mượn bút của mình.
Trên cành cây cao, chim mẹ đang mớm mồi cho chim con. Đàn chim con há mỏ chờ mẹ. Chúng kêu chiêm chiếp không ngừng.||Chim mẹ đang làm gì?||Hót líu lo;Xây tổ;Bay đi xa;Mớm mồi cho chim con||3||Đoạn văn viết: chim mẹ đang mớm mồi cho chim con.
Quê em có dòng sông Hồng đỏ nặng phù sa. Hai bên bờ là những bãi ngô xanh mướt. Chiều chiều, trẻ con ra bờ sông thả diều.||Hai bên bờ sông có gì?||Những bãi ngô xanh mướt;Những ngôi nhà cao tầng;Những rặng dừa;Những cánh đồng muối||0||Hai bên bờ là những bãi ngô xanh mướt.
Mẹ đi làm về muộn. Bé Na đã tự nấu cơm, quét nhà và tưới cây. Mẹ về thấy nhà cửa sạch sẽ, mẹ ôm Na và khen con ngoan.||Mẹ khen Na vì điều gì?||Vì Na học giỏi;Vì Na đã giúp mẹ làm việc nhà;Vì Na hát hay;Vì Na đi học đúng giờ||1||Na tự nấu cơm, quét nhà, tưới cây nên mẹ khen con ngoan.
Cây phượng già đứng ở góc sân trường. Thân cây xù xì, cành lá xum xuê. Mùa hè, hoa phượng nở đỏ rực như những ngọn lửa.||Hoa phượng được so sánh với gì?||Những ngôi sao;Những chiếc ô;Những ngọn lửa;Những đám mây||2||Hoa phượng nở đỏ rực như những ngọn lửa.
Nam thích đọc sách. Mỗi tuần, Nam đến thư viện mượn hai cuốn truyện. Đọc xong, Nam kể lại cho em gái nghe.||Mỗi tuần, Nam mượn mấy cuốn truyện?||Một cuốn;Ba cuốn;Bốn cuốn;Hai cuốn||3||Mỗi tuần, Nam đến thư viện mượn hai cuốn truyện.
Đêm Trung thu, trăng sáng vằng vặc. Các bạn nhỏ rước đèn ông sao đi khắp xóm. Tiếng trống múa lân rộn ràng.||Đêm Trung thu, các bạn nhỏ làm gì?||Rước đèn ông sao;Đốt lửa trại;Đi tắm biển;Gói bánh chưng||0||Các bạn nhỏ rước đèn ông sao đi khắp xóm.
Chú Sóc có cái đuôi to và xù. Sóc nhảy thoăn thoắt từ cành này sang cành khác. Mùa thu, Sóc nhặt hạt dẻ cất vào hốc cây để dành cho mùa đông.||Sóc cất hạt dẻ để làm gì?||Để tặng bạn;Để dành cho mùa đông;Để trồng cây;Để chơi đùa||1||Sóc nhặt hạt dẻ cất vào hốc cây để dành cho mùa đông.""".split("\n")

DIALOGUES = """Giờ ra chơi{,} Minh hỏi Hùng{:}
- Cậu có muốn chơi đá cầu với tớ không{?}
Hùng vui vẻ đáp{:}
- Có chứ{!} Mình cùng ra sân nhé{.}
---
Buổi tối{,} Lan hỏi mẹ{:}
- Mẹ ơi{,} ngày mai trời có mưa không ạ{?}
Mẹ nhìn trời rồi nói{:}
- Trời nhiều sao thế này thì mai sẽ nắng đấy con ạ{.}
---
Thấy bà xách giỏ nặng{,} Tuấn chạy lại nói{:}
- Bà ơi{,} để cháu xách giúp bà ạ{!}
Bà cười hiền{:}
- Cháu bà ngoan quá{!}
---
Cô giáo hỏi cả lớp{:}
- Bạn nào biết con vật nào được gọi là chúa tể rừng xanh{?}
Nam giơ tay{:}
- Thưa cô{,} đó là con hổ ạ{.}
---
Chủ nhật{,} bố hỏi Bin{:}
- Con muốn đi sở thú hay đi công viên{?}
Bin reo lên{:}
- Con muốn đi sở thú để xem voi ạ{!}
---
Mai làm rơi bút của Hà{,} Mai vội nói{:}
- Tớ xin lỗi{,} tớ không cố ý{.}
Hà mỉm cười{:}
- Không sao đâu{,} cậu đừng lo{!}
---
Sáng sớm{,} Hoa chào ông{:}
- Cháu chào ông ạ{!}
Ông hỏi{:}
- Hôm nay cháu có giờ học vẽ phải không{?}
---
Trên đường đi học{,} Nga hỏi bạn{:}
- Cậu đã làm bài tập toán chưa{?}
Trang đáp{:}
- Tớ làm xong từ tối qua rồi{.}
---
Thấy em bé khóc{,} chị Thảo dỗ{:}
- Em ngoan nào{,} chị cho em chơi gấu bông nhé{!}
Em bé nín khóc và cười toe{.}
---
Bạn Hưng hỏi bác bảo vệ{:}
- Bác ơi{,} thư viện trường mình mở cửa lúc mấy giờ ạ{?}
Bác ân cần trả lời{:}
- Thư viện mở cửa lúc bảy giờ sáng cháu ạ{.}""".split("\n---\n")

TYPED_PARAS = """Đây là chú gà trống nhà em.[g] Bộ lông chú óng ánh như tơ.[d] Sáng sớm, chú đứng trên đống rơm gáy vang.[h] Cái mào của chú đỏ rực.[d]
Bạn Hùng là bạn thân của em.[g] Hùng rất vui tính và hài hước.[d] Giờ ra chơi, Hùng thường rủ em đá cầu.[h] Hùng giúp em học toán.[h]
Mẹ em là giáo viên.[g] Mẹ có mái tóc dài óng mượt.[d] Tối nào mẹ cũng chấm bài cho học sinh.[h] Giọng mẹ ấm áp, dịu dàng.[d]
Đây là chiếc cặp sách của em.[g] Chiếc cặp màu xanh da trời.[d] Em đựng sách vở và hộp bút trong cặp.[h] Hai quai đeo của cặp rất chắc chắn.[d]
Ông em là bộ đội về hưu.[g] Ông rất hiền và vui tính.[d] Chiều chiều, ông chăm sóc vườn cây cảnh.[h] Ông kể cho em nghe chuyện thời ông đi bộ đội.[h]
Hoa hồng nhung là loài hoa mẹ thích nhất.[g] Cánh hoa đỏ thắm và mềm như nhung.[d] Mỗi sáng, em tưới nước cho cây hồng.[h] Hương hoa thơm ngào ngạt.[d]
Đây là con mèo Mướp của bà.[g] Bộ lông Mướp vằn vện.[d] Mướp rình bắt chuột rất giỏi.[h] Đôi mắt Mướp tròn xanh biếc.[d]
Trường em là Trường Tiểu học Hòa Bình.[g] Ngôi trường rộng và sạch đẹp.[d] Các bạn học sinh vui chơi dưới gốc bàng.[h] Thầy cô trong trường rất tận tình.[d]
Bé Bông là em họ của tôi.[g] Bông nhỏ nhắn và xinh xắn.[d] Bông thích vẽ những bông hoa.[h] Má Bông hồng hào và phúng phính.[d]
Đây là dòng sông quê em.[g] Nước sông trong xanh và mát lành.[d] Chiều chiều, bọn trẻ ra sông tắm mát.[h] Bác lái đò chèo thuyền chở lúa về làng.[h]""".split("\n")

COUNT_SENT = """Bạn Lan [h:quét] nhà và [h:lau] bàn rất [d:sạch].
Chú chó [d:nhỏ] [h:chạy] ra cổng [h:đón] em.
Bầu trời [d:xanh] [d:cao] và rất [d:trong].
Em [h:tưới] cây và [h:nhổ] cỏ trong vườn.
Bà [h:kể] chuyện bằng giọng [d:ấm áp] và [d:hiền hậu].
Những quả cam [d:chín] [d:vàng] [d:mọng] trên cây.
Bố [h:sửa] chiếc xe đạp [d:cũ] cho em.
Đàn cá [h:bơi] [d:nhanh] trong hồ nước [d:trong].
Mẹ [h:nấu] một nồi canh [d:ngọt] và [d:thơm].
Các bạn [h:hát] và [h:múa] rất [d:vui].
Chú voi [d:to] [d:khỏe] [h:kéo] gỗ giúp người.
Em [h:đọc] một cuốn truyện rất [d:hay].""".split("\n")

KNOW = """Bộ phận nào giúp chúng ta nhìn thấy mọi vật?|Mắt|Mũi;Tai;Lưỡi|Mắt giúp chúng ta nhìn thấy mọi vật xung quanh.
Bộ phận nào giúp chúng ta ngửi được mùi thơm?|Mũi|Mắt;Tai;Tay|Mũi giúp chúng ta ngửi được các mùi.
Mỗi ngày, chúng ta nên đánh răng ít nhất mấy lần?|Hai lần|Không cần đánh;Mỗi tuần một lần;Mỗi tháng một lần|Nên đánh răng ít nhất hai lần mỗi ngày: buổi sáng và trước khi đi ngủ.
Khi đi bộ trên đường phố, em nên đi ở đâu?|Trên vỉa hè|Giữa lòng đường;Trên dải phân cách;Sát bên xe ô tô|Người đi bộ phải đi trên vỉa hè; nơi không có vỉa hè thì đi sát mép đường.
Đèn tín hiệu giao thông màu nào báo hiệu phải dừng lại?|Màu đỏ|Màu xanh;Màu tím;Màu trắng|Đèn đỏ: dừng lại; đèn vàng: đi chậm, chuẩn bị dừng; đèn xanh: được đi.
Đèn tín hiệu giao thông màu xanh báo hiệu điều gì?|Được đi|Phải dừng lại;Phải đi lùi;Phải quay đầu|Đèn xanh báo hiệu được phép đi.
Khi ngồi sau xe máy, em cần làm gì để an toàn?|Đội mũ bảo hiểm và ngồi ngay ngắn|Đứng lên yên xe;Buông hai tay;Ngồi quay ngược lại|Khi đi xe máy phải đội mũ bảo hiểm, ngồi ngay ngắn và bám chắc người ngồi trước.
Rễ cây có nhiệm vụ gì?|Hút nước và chất khoáng nuôi cây|Làm cho hoa nở;Giúp cây bay đi;Tạo ra mùi thơm|Rễ cây hút nước, chất khoáng từ đất để nuôi cây và giữ cho cây đứng vững.
Con vật nào sau đây đẻ trứng?|Con gà|Con chó;Con mèo;Con bò|Gà đẻ trứng; chó, mèo, bò đẻ con.
Cá thở bằng bộ phận nào?|Mang|Mũi;Tai;Vây|Cá sống dưới nước và thở bằng mang.
Con vật nào được gọi là “chúa tể rừng xanh”?|Con hổ|Con thỏ;Con sóc;Con nai|Hổ to khỏe, dũng mãnh nên được gọi là chúa tể rừng xanh.
Con vật nào có chiếc vòi dài?|Con voi|Con hươu;Con ngựa;Con khỉ|Voi có chiếc vòi dài dùng để lấy thức ăn và uống nước.
Mặt Trời mọc ở hướng nào?|Hướng Đông|Hướng Tây;Hướng Nam;Hướng Bắc|Mặt Trời mọc ở hướng Đông và lặn ở hướng Tây.
Mặt Trời lặn ở hướng nào?|Hướng Tây|Hướng Đông;Hướng Nam;Hướng Bắc|Mặt Trời mọc ở hướng Đông và lặn ở hướng Tây.
Một năm có bao nhiêu tháng?|12 tháng|10 tháng;7 tháng;24 tháng|Một năm có 12 tháng.
Một tuần lễ có mấy ngày?|7 ngày|5 ngày;10 ngày;12 ngày|Một tuần có 7 ngày: từ thứ Hai đến Chủ nhật.
Miền Bắc nước ta có mấy mùa?|Bốn mùa|Hai mùa;Một mùa;Sáu mùa|Miền Bắc có bốn mùa: xuân, hạ, thu, đông.
Miền Nam nước ta có hai mùa nào?|Mùa mưa và mùa khô|Mùa xuân và mùa đông;Mùa hạ và mùa thu;Mùa lạnh và mùa tuyết|Miền Nam có hai mùa rõ rệt: mùa mưa và mùa khô.
Khi trời mưa có sấm sét, em không nên làm gì?|Đứng trú dưới gốc cây to|Ở yên trong nhà;Tránh xa cột điện;Tránh xa chỗ ngập nước|Khi có sấm sét không được trú dưới gốc cây to vì dễ bị sét đánh.
Thức ăn nào sau đây có nhiều chất đạm?|Trứng|Kẹo;Nước ngọt;Đường|Trứng, thịt, cá, đậu là những thức ăn giàu chất đạm.
Để phòng bệnh giun, em cần làm gì?|Rửa tay trước khi ăn và sau khi đi vệ sinh|Ăn rau sống chưa rửa;Đi chân đất;Uống nước lã|Rửa tay sạch, ăn chín uống sôi giúp phòng bệnh giun.
Em nên làm gì khi thấy bạn bị ngã chảy máu?|Báo ngay cho thầy cô hoặc người lớn|Bỏ đi chỗ khác;Trêu bạn;Lấy tay bẩn bịt vết thương|Cần báo ngay người lớn để giúp bạn sơ cứu.
Số điện thoại nào dùng để gọi cứu hỏa?|114|113;115;116|114 là số cứu hỏa, cứu nạn; 113 là công an; 115 là cấp cứu y tế.
Số điện thoại nào dùng để gọi cấp cứu y tế?|115|113;114;116|115 là số cấp cứu y tế; 113 là công an; 114 là cứu hỏa.
Ai là người trồng lúa làm ra hạt gạo?|Bác nông dân|Bác sĩ;Chú công an;Cô thợ may|Bác nông dân trồng lúa để làm ra hạt gạo.
Người làm công việc khám và chữa bệnh là ai?|Bác sĩ|Kĩ sư;Phi công;Nhà văn|Bác sĩ khám và chữa bệnh cho mọi người.
Đồ vật nào sau đây dễ gây cháy, em không được nghịch?|Bật lửa|Quyển sách;Gấu bông;Thước kẻ|Bật lửa, diêm có thể gây cháy, rất nguy hiểm.
Trái Đất có dạng hình gì?|Hình cầu|Hình vuông;Hình tam giác;Hình chữ nhật|Trái Đất có dạng hình cầu.
Vật nào chiếu sáng và sưởi ấm Trái Đất?|Mặt Trời|Mặt Trăng;Đám mây;Cầu vồng|Mặt Trời chiếu sáng và sưởi ấm Trái Đất.
Cây xanh mang lại lợi ích gì cho con người?|Cho bóng mát và làm không khí trong lành|Làm bẩn không khí;Gây tiếng ồn;Làm nước bị bẩn|Cây xanh cho bóng mát, cho quả và làm không khí trong lành.
Việc làm nào giúp bảo vệ môi trường?|Bỏ rác đúng nơi quy định|Vứt rác xuống sông;Bẻ cành cây;Đốt rác bừa bãi|Bỏ rác đúng nơi quy định giúp môi trường sạch đẹp.
Chúng ta nên uống loại nước nào?|Nước đun sôi để nguội|Nước ao hồ;Nước lã chưa đun;Nước mưa đọng|Nên uống nước đã đun sôi để nguội hoặc nước sạch đóng chai.
Ngày Nhà giáo Việt Nam là ngày nào?|Ngày 20 tháng 11|Ngày 1 tháng 6;Ngày 2 tháng 9;Ngày 8 tháng 3|Ngày 20 tháng 11 là Ngày Nhà giáo Việt Nam.
Ngày Quốc tế Thiếu nhi là ngày nào?|Ngày 1 tháng 6|Ngày 20 tháng 11;Ngày 2 tháng 9;Ngày 8 tháng 3|Ngày 1 tháng 6 là Ngày Quốc tế Thiếu nhi.
Ngày Quốc khánh nước Việt Nam là ngày nào?|Ngày 2 tháng 9|Ngày 1 tháng 1;Ngày 20 tháng 11;Ngày 1 tháng 6|Ngày 2 tháng 9 năm 1945, Bác Hồ đọc Tuyên ngôn Độc lập; đó là ngày Quốc khánh.
Tết Trung thu vào ngày nào âm lịch?|Rằm tháng Tám|Mùng 1 tháng Giêng;Rằm tháng Giêng;Mùng 5 tháng 5|Tết Trung thu là ngày rằm (15) tháng Tám âm lịch.
Lá cờ Tổ quốc Việt Nam có hình dạng thế nào?|Nền đỏ, ở giữa có ngôi sao vàng năm cánh|Nền xanh, sao trắng;Nền vàng, sao đỏ;Nền trắng, sao xanh|Quốc kì Việt Nam là cờ đỏ sao vàng năm cánh.
Thủ đô của nước Việt Nam là thành phố nào?|Hà Nội|Huế;Đà Nẵng;Cần Thơ|Hà Nội là thủ đô của nước Việt Nam.
Thành phố nào được mang tên Bác Hồ?|Thành phố Hồ Chí Minh|Hà Nội;Hải Phòng;Đà Nẵng|Thành phố Sài Gòn được mang tên Bác: Thành phố Hồ Chí Minh.
Con vật nào giúp nhà nông kéo cày?|Con trâu|Con mèo;Con gà;Con chó|Trâu to khỏe, giúp nhà nông kéo cày, kéo bừa.
Loài cây nào thường mọc thành lũy quanh làng, là hình ảnh quen thuộc của làng quê Việt Nam?|Cây tre|Cây xương rồng;Cây thông;Cây táo|Lũy tre xanh bao quanh làng là hình ảnh quen thuộc của làng quê Việt Nam.
Đi học về, việc đầu tiên em nên làm là gì?|Chào ông bà, bố mẹ|Vứt cặp lung tung;Bật ti vi ngay;Chạy ra đường chơi|Đi học về, em lễ phép chào ông bà, bố mẹ.
Các thành viên trong gia đình cần đối xử với nhau thế nào?|Yêu thương, quan tâm, giúp đỡ nhau|Cãi nhau;Không nói chuyện với nhau;Tranh giành đồ|Gia đình hạnh phúc khi mọi người yêu thương, quan tâm, giúp đỡ nhau.
Trong giờ học, khi muốn phát biểu em cần làm gì?|Giơ tay xin phép thầy cô|Nói to cắt lời bạn;Đứng lên chạy quanh lớp;Gõ bàn thật mạnh|Muốn phát biểu, em giơ tay và chờ thầy cô cho phép.
Mùa đông, em cần làm gì để giữ ấm cơ thể?|Mặc áo ấm, quàng khăn, đi tất|Mặc áo cộc;Tắm nước lạnh ngoài trời;Đi chân đất|Mùa đông cần mặc ấm, quàng khăn, đi tất để không bị ốm.
Con vật nào sau đây biết bay?|Chim bồ câu|Con lợn;Con trâu;Con rắn|Chim bồ câu có cánh và biết bay.
Con ong mang lại lợi ích gì?|Cho mật ngọt và giúp hoa thụ phấn|Phá hoại mùa màng;Truyền bệnh sốt xuất huyết;Làm hỏng nhà cửa|Ong cho mật và giúp hoa thụ phấn để kết quả.
Hoa mai vàng thường nở vào dịp nào?|Tết Nguyên đán|Tết Trung thu;Ngày 1 tháng 6;Ngày 20 tháng 11|Hoa mai vàng nở vào dịp Tết Nguyên đán, nhất là ở miền Nam.
Bệnh sốt xuất huyết do con vật nào truyền?|Con muỗi|Con mèo;Con gà;Con bướm|Muỗi vằn truyền bệnh sốt xuất huyết; cần ngủ màn và diệt muỗi.""".split("\n")

AD_SENT = """Chú {tr}âu đang gặm cỏ {tr}ên bờ đê.
{Tr}ời {tr}ong xanh, đàn {ch}im bay lượn.
Bé Na {ch}ăm {ch}ỉ {tr}ồng hoa trong vườn.
Mẹ mua cho em một quả {ch}anh và một {ch}ùm nho.
Em {ch}ơi xếp hình cùng em gái {tr}ong phòng.
Bà {x}ào rau cải cho bữa trưa.
Ngôi {s}ao {s}áng lấp lánh trên bầu trời đêm.
Bố làm một chiếc {x}ích đu nhỏ ngoài {s}ân.
Bạn Hà {x}ếp {s}ách vở ngay ngắn.
Mùa {x}uân, cây cối đâm chồi {x}anh tươi.
{Gi}ờ ra chơi, chúng em {r}ủ nhau nhảy {d}ây.
Mẹ {r}ửa {r}au ở vòi nước.
Cơn mưa {r}ào làm mát {d}ịu cả khu vườn.
Em {gi}úp bà {d}ọn {d}ẹp góc học tập.
Mặt {n}ước {l}ong {l}anh dưới ánh trăng.
Em đội {n}ón {l}á đi học dưới trời {n}ắng.
{L}ớp em {l}uôn chăm ngoan và đoàn kết.
Bà {n}ấu một {n}ồi xôi gấc thơm phức.
Chú {ngh}é con nằm {ng}ủ bên trâu mẹ.
Em lấy {k}éo cắt giấy thật {c}ẩn thận.
Bố kê lại bàn {gh}ế cho {g}ọn {g}àng.
Bạn Na rất {ng}oan và biết {ngh}e lời ông bà.""".split("\n")
