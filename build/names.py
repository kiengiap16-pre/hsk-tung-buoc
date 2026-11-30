# Tạo app/data/names.json: bảng dịch họ tên tiếng Việt sang chữ Hán + pinyin.
# Dữ liệu tự soạn theo âm Hán Việt; tham khảo bảng họ, tên đệm, tên phổ biến ở
# trungtamhoavan.com (bài "Dịch tên tiếng Việt sang tiếng Trung") để chọn chữ thông dụng.
# Mỗi dòng: âm tiết | chữ Hán | pinyin | nghĩa Việt | nghĩa Anh. Cùng âm tiết: dòng trên là lựa chọn phổ biến hơn.
# Âm tiết không có trong bảng: lấy chữ có cùng âm Hán Việt trong chars.json (chữ HSK, cấp thấp trước).
# Chạy: python3 build/names.py
import json, os, re, unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

SURNAMES = """
Nguyễn|阮|Ruǎn|họ Nguyễn|Nguyen (surname)
Trần|陈|Chén|họ Trần|Tran (surname)
Lê|黎|Lí|họ Lê|Le (surname)
Phạm|范|Fàn|họ Phạm|Pham (surname)
Hoàng|黄|Huáng|màu vàng|yellow
Huỳnh|黄|Huáng|màu vàng (Hoàng đọc theo miền Nam)|yellow
Phan|潘|Pān|họ Phan|Pan (surname)
Vũ|武|Wǔ|võ, mạnh mẽ|martial
Võ|武|Wǔ|võ, mạnh mẽ (Vũ đọc theo miền Nam)|martial
Đặng|邓|Dèng|họ Đặng|Deng (surname)
Bùi|裴|Péi|họ Bùi|Pei (surname)
Đỗ|杜|Dù|họ Đỗ|Du (surname)
Hồ|胡|Hú|họ Hồ|Hu (surname)
Ngô|吴|Wú|họ Ngô|Wu (surname)
Dương|杨|Yáng|cây dương|poplar
Lý|李|Lǐ|cây mận|plum
Lí|李|Lǐ|cây mận|plum
Cao|高|Gāo|cao|tall, high
Châu|周|Zhōu|vòng, chu đáo|circuit, thorough
Chu|朱|Zhū|màu đỏ son|vermilion
Chu|周|Zhōu|vòng, chu đáo|circuit, thorough
Doãn|尹|Yǐn|họ Doãn|Yin (surname)
Đinh|丁|Dīng|họ Đinh|Ding (surname)
Đoàn|段|Duàn|đoạn|section
Đổng|董|Dǒng|họ Đổng|Dong (surname)
Đường|唐|Táng|nhà Đường|Tang (dynasty)
Giang|江|Jiāng|sông|river
Hà|何|Hé|họ Hà|He (surname)
Hàn|韩|Hán|họ Hàn|Han (surname)
Hầu|侯|Hóu|tước hầu|marquis
Hồng|洪|Hóng|lớn, mênh mông|vast
Hứa|许|Xǔ|hứa|promise
Kha|柯|Kē|cành cây|branch
Khổng|孔|Kǒng|họ Khổng|Kong (surname)
Khúc|曲|Qū|khúc nhạc|melody
Kiều|乔|Qiáo|cao lớn|tall
Kim|金|Jīn|vàng, kim loại|gold
La|罗|Luó|lưới|net
Lại|赖|Lài|nhờ cậy|rely on
Lâm|林|Lín|rừng|forest
Lạc|骆|Luò|họ Lạc|Luo (surname)
Liêu|廖|Liào|họ Liêu|Liao (surname)
Liễu|柳|Liǔ|cây liễu|willow
Lục|陆|Lù|đất liền|land
Lương|梁|Liáng|xà nhà|beam
Lưu|刘|Liú|họ Lưu|Liu (surname)
Mã|马|Mǎ|ngựa|horse
Mai|梅|Méi|hoa mai|plum blossom
Mạc|莫|Mò|họ Mạc|Mo (surname)
Mạnh|孟|Mèng|họ Mạnh|Meng (surname)
Nghiêm|严|Yán|nghiêm|strict
Ngụy|魏|Wèi|họ Ngụy|Wei (surname)
Nguỵ|魏|Wèi|họ Ngụy|Wei (surname)
Ninh|宁|Níng|yên ổn|peaceful
Nông|农|Nóng|nhà nông|farmer
Ông|翁|Wēng|ông|old man
Phí|费|Fèi|họ Phí|Fei (surname)
Phó|傅|Fù|họ Phó|Fu (surname)
Phương|方|Fāng|phương hướng|direction
Phùng|冯|Féng|họ Phùng|Feng (surname)
Quách|郭|Guō|thành ngoài|outer city wall
Quan|关|Guān|cửa ải|pass
Quản|管|Guǎn|quản lý|manage
Quế|桂|Guì|cây quế|cassia
Sầm|岑|Cén|núi nhỏ|hill
Tạ|谢|Xiè|cảm tạ|thank
Tăng|曾|Zēng|họ Tăng|Zeng (surname)
Thái|蔡|Cài|họ Thái|Cai (surname)
Thạch|石|Shí|đá|stone
Thân|申|Shēn|họ Thân|Shen (surname)
Thẩm|沈|Shěn|họ Thẩm|Shen (surname)
Thịnh|盛|Shèng|thịnh vượng|flourishing
Thôi|崔|Cuī|họ Thôi|Cui (surname)
Tiêu|萧|Xiāo|họ Tiêu|Xiao (surname)
Tiết|薛|Xuē|họ Tiết|Xue (surname)
Tô|苏|Sū|sống lại|revive
Tôn|孙|Sūn|cháu|grandchild
Tống|宋|Sòng|nhà Tống|Song (dynasty)
Trịnh|郑|Zhèng|họ Trịnh|Zheng (surname)
Triệu|赵|Zhào|họ Triệu|Zhao (surname)
Trương|张|Zhāng|mở rộng|spread open
Từ|徐|Xú|thong thả|slowly
Uông|汪|Wāng|nước sâu rộng|vast water
Văn|文|Wén|văn chương|literature
Vi|韦|Wéi|họ Vi|Wei (surname)
Viên|袁|Yuán|họ Viên|Yuan (surname)
Vương|王|Wáng|vua|king
Yên|燕|Yān|chim én|swallow
Giáp|甲|Jiǎ|đứng đầu (can Giáp)|first (Heavenly Stem)
Âu|欧|Ōu|họ Âu|Ou (surname)
Ân|殷|Yīn|họ Ân|Yin (surname)
Bạch|白|Bái|màu trắng|white
Bành|彭|Péng|họ Bành|Peng (surname)
Bế|闭|Bì|họ Bế|Bi (surname)
Biện|卞|Biàn|họ Biện|Bian (surname)
Bì|皮|Pí|họ Bì|Pi (surname)
Cái|盖|Gài|họ Cái|Gai (surname)
Cấn|艮|Gèn|quẻ Cấn|Gen (trigram)
Cầm|琴|Qín|đàn|zither
Cổ|古|Gǔ|xưa|ancient
Cố|顾|Gù|họ Cố|Gu (surname)
Công|公|Gōng|công bằng|fair
Cù|瞿|Qú|họ Cù|Qu (surname)
Cung|宫|Gōng|cung điện|palace
Chung|钟|Zhōng|chuông|bell
Chúc|祝|Zhù|chúc phúc|bless
Diêu|姚|Yáo|họ Diêu|Yao (surname)
Diệp|叶|Yè|lá|leaf
Dư|余|Yú|họ Dư|Yu (surname)
Đàm|谭|Tán|họ Đàm|Tan (surname)
Đào|陶|Táo|đồ gốm|pottery
Đậu|窦|Dòu|họ Đậu|Dou (surname)
Điền|田|Tián|ruộng|field
Điêu|刁|Diāo|họ Điêu|Diao (surname)
Đới|戴|Dài|đội, mang|wear
Đồ|涂|Tú|họ Đồ|Tu (surname)
Đồng|童|Tóng|trẻ thơ|child
Đông|东|Dōng|phương đông|east
Hạ|夏|Xià|mùa hè|summer
Hàm|含|Hán|bao hàm|contain
Hình|邢|Xíng|họ Hình|Xing (surname)
Hoa|华|Huá|tinh hoa|splendid
Hoắc|霍|Huò|họ Hoắc|Huo (surname)
Hoàng Phủ|皇甫|Huángfǔ|họ kép Hoàng Phủ|Huangfu (surname)
Khâu|邱|Qiū|họ Khâu|Qiu (surname)
Khương|姜|Jiāng|họ Khương|Jiang (surname)
Khang|康|Kāng|an khang|healthy
Khuất|屈|Qū|họ Khuất|Qu (surname)
Khúc|曲|Qū|khúc nhạc|melody
Kiểu|矫|Jiǎo|họ Kiểu|Jiao (surname)
Lã|吕|Lǚ|họ Lã (Lữ)|Lü (surname)
Lữ|吕|Lǚ|họ Lữ|Lü (surname)
Lam|蓝|Lán|màu lam|blue
Lăng|凌|Líng|họ Lăng|Ling (surname)
Lò|卢|Lú|họ Lò (Lư)|Lu (surname)
Lư|卢|Lú|họ Lư|Lu (surname)
Lôi|雷|Léi|sấm|thunder
Lộc|陆|Lù|họ Lộc|Lu (surname)
Lục|陆|Lù|đất liền|land
Ma|麻|Má|họ Ma|Ma (surname)
Mạch|麦|Mài|lúa mạch|wheat
Mẫn|闵|Mǐn|họ Mẫn|Min (surname)
Mao|毛|Máo|lông|fur
Mông|蒙|Méng|họ Mông|Meng (surname)
Mộc|木|Mù|cây|tree
Ngạc|鄂|È|họ Ngạc|E (surname)
Nhạc|岳|Yuè|núi lớn|high mountain
Nhâm|任|Rén|họ Nhâm (Nhậm)|Ren (surname)
Nhậm|任|Rén|họ Nhậm|Ren (surname)
Nhan|颜|Yán|dung nhan|countenance
Nhữ|汝|Rǔ|họ Nhữ|Ru (surname)
Ôn|温|Wēn|ấm áp|warm
Phong|封|Fēng|họ Phong|Feng (surname)
Phù|符|Fú|họ Phù|Fu (surname)
Quang|光|Guāng|ánh sáng|light
Sái|柴|Chái|họ Sài|Chai (surname)
Sài|柴|Chái|họ Sài|Chai (surname)
Sơn|山|Shān|núi|mountain
Tào|曹|Cáo|họ Tào|Cao (surname)
Tần|秦|Qín|nhà Tần|Qin (dynasty)
Tất|毕|Bì|họ Tất|Bi (surname)
Thang|汤|Tāng|họ Thang|Tang (surname)
Thi|施|Shī|họ Thi|Shi (surname)
Thiều|韶|Sháo|tươi đẹp|beautiful
Thường|常|Cháng|họ Thường|Chang (surname)
Tiền|钱|Qián|tiền|money
Tôn Thất|尊室|Zūnshì|họ kép Tôn Thất|Tonthat (surname)
Trác|卓|Zhuó|xuất chúng|outstanding
Trang|庄|Zhuāng|trang nghiêm|dignified
Trình|程|Chéng|họ Trình|Cheng (surname)
Ứng|应|Yìng|họ Ứng|Ying (surname)
Ung|雍|Yōng|hòa nhã|harmonious
Vạn|万|Wàn|vạn, muôn|ten thousand
Vu|于|Yú|họ Vu|Yu (surname)
Vưu|尤|Yóu|họ Vưu|You (surname)
Xa|车|Chē|họ Xa|Che (surname)
Âu Dương|欧阳|Ōuyáng|họ kép Âu Dương|Ouyang (surname)
Tư Mã|司马|Sīmǎ|họ kép Tư Mã|Sima (surname)
"""

GIVEN = """
Thị|氏|Shì|(tên đệm nữ)|(female middle name)
Văn|文|Wén|văn chương|literature, culture
Văn|雯|Wén|mây có hoa văn|patterned clouds
Ái|爱|Ài|yêu thương|love
An|安|Ān|bình an|peace, safety
Ân|恩|Ēn|ân tình|grace, kindness
Ấn|印|Yìn|con dấu|seal
Anh|英|Yīng|anh tài, tinh hoa|outstanding, heroic
Anh|瑛|Yīng|ngọc đẹp|jade-like stone
Ánh|映|Yìng|ánh chiếu|reflect, shine
Ảnh|影|Yǐng|hình bóng|shadow, image
Âu|欧|Ōu|châu Âu|Europe
Bá|伯|Bó|bác, người đứng đầu|elder, earl
Bắc|北|Běi|phương bắc|north
Bách|百|Bǎi|trăm|hundred
Bách|柏|Bǎi|cây bách|cypress
Bạch|白|Bái|màu trắng|white
Ban|班|Bān|lớp, ban|class
Bằng|朋|Péng|bạn bè|friend
Bằng|鹏|Péng|chim bằng|roc (great bird)
Bảo|宝|Bǎo|quý báu|treasure
Bảo|保|Bǎo|bảo vệ|protect
Bích|碧|Bì|xanh biếc|jade green
Biên|边|Biān|biên giới|border
Bình|平|Píng|bình yên|peaceful, even
Bính|丙|Bǐng|can Bính|third Heavenly Stem
Bội|佩|Pèi|kính phục, ngọc đeo|admire
Cảnh|景|Jǐng|cảnh đẹp|scenery
Ca|歌|Gē|bài ca|song
Cầm|琴|Qín|đàn|zither
Cẩm|锦|Jǐn|gấm|brocade
Căn|根|Gēn|gốc rễ|root
Cát|吉|Jí|may mắn|lucky
Cầu|球|Qiú|quả cầu|ball
Châm|针|Zhēn|kim|needle
Chân|真|Zhēn|chân thật|true
Châu|珠|Zhū|ngọc trai|pearl
Châu|周|Zhōu|vòng, chu đáo|thorough
Chi|芝|Zhī|cỏ chi (linh chi)|lingzhi herb
Chi|枝|Zhī|cành|branch
Chí|志|Zhì|ý chí|will, ambition
Chiến|战|Zhàn|chiến đấu|battle
Chiêu|昭|Zhāo|sáng sủa|bright
Chinh|征|Zhēng|chinh phục|conquer
Chính|正|Zhèng|chính trực|upright
Chính|政|Zhèng|chính sự|government
Chỉnh|整|Zhěng|chỉnh tề|neat
Chu|周|Zhōu|chu đáo|thorough
Chung|忠|Zhōng|trung thành (đọc Chung)|loyal
Chung|钟|Zhōng|chuông|bell
Chương|章|Zhāng|chương, văn chương|chapter
Chưởng|掌|Zhǎng|bàn tay|palm
Cơ|基|Jī|nền móng|foundation
Công|公|Gōng|công bằng|fair, public
Công|功|Gōng|công lao|merit
Cúc|菊|Jú|hoa cúc|chrysanthemum
Cung|宫|Gōng|cung điện|palace
Cường|强|Qiáng|mạnh mẽ|strong
Cương|刚|Gāng|cứng cỏi|firm
Cửu|久|Jiǔ|lâu dài|long-lasting
Dạ|夜|Yè|đêm|night
Dân|民|Mín|nhân dân|people
Danh|名|Míng|danh tiếng|name, fame
Dao|瑶|Yáo|ngọc dao|precious jade
Di|怡|Yí|vui vẻ|joyful
Diễm|艳|Yàn|diễm lệ|gorgeous
Diệp|叶|Yè|lá|leaf
Diệu|妙|Miào|kỳ diệu|wonderful
Dinh|营|Yíng|doanh trại|camp
Doanh|盈|Yíng|đầy đủ|full
Du|游|Yóu|du ngoạn|travel
Dư|余|Yú|dư dả|abundant
Dự|誉|Yù|danh dự|honor
Dục|育|Yù|giáo dục|nurture
Dung|蓉|Róng|hoa phù dung|hibiscus
Dung|容|Róng|dung mạo, bao dung|appearance, tolerance
Dũng|勇|Yǒng|dũng cảm|brave
Dụng|用|Yòng|sử dụng|use
Dương|阳|Yáng|mặt trời|sun
Dương|洋|Yáng|đại dương|ocean
Duy|维|Wéi|duy trì|maintain
Duy|惟|Wéi|duy nhất|only
Duyên|缘|Yuán|duyên phận|fate, affinity
Duyệt|悦|Yuè|vui mừng|delighted
Đài|台|Tái|đài|platform
Đại|大|Dà|to lớn|great
Đam|担|Dān|gánh vác|shoulder
Đàm|谈|Tán|đàm luận|talk
Đan|丹|Dān|màu đỏ son|cinnabar red
Đang|当|Dāng|đảm đương|undertake
Đăng|登|Dēng|leo lên|ascend
Đăng|灯|Dēng|đèn|lamp
Đạo|道|Dào|đạo lý|the Way
Đào|桃|Táo|hoa đào|peach
Đạt|达|Dá|thành đạt|achieve
Điềm|恬|Tián|điềm tĩnh|calm
Điền|田|Tián|ruộng|field
Điển|典|Diǎn|kinh điển|classic
Điệp|蝶|Dié|bươm bướm|butterfly
Đình|廷|Tíng|triều đình|royal court
Đình|庭|Tíng|sân, gia đình|courtyard
Đình|亭|Tíng|đình|pavilion
Định|定|Dìng|ổn định|settled
Đoan|端|Duān|đoan chính|upright
Đô|都|Dū|kinh đô|capital
Độ|度|Dù|độ lượng|degree, tolerance
Đông|东|Dōng|phương đông|east
Đông|冬|Dōng|mùa đông|winter
Đồng|同|Tóng|cùng nhau|together
Đức|德|Dé|đạo đức|virtue
Được|得|Dé|đạt được|obtain
Gấm|锦|Jǐn|gấm|brocade
Gia|嘉|Jiā|tốt đẹp|excellent
Gia|家|Jiā|gia đình|family
Giai|佳|Jiā|tốt đẹp|fine, good
Giang|江|Jiāng|sông|river
Giao|交|Jiāo|giao lưu|exchange
Giáp|甲|Jiǎ|đứng đầu|first
Hà|河|Hé|sông|river
Hà|荷|Hé|hoa sen|lotus
Hạ|夏|Xià|mùa hè|summer
Hải|海|Hǎi|biển|sea
Hàm|涵|Hán|bao hàm|contain
Hán|汉|Hàn|người Hán|Han Chinese
Hân|欣|Xīn|vui mừng|joyful
Hằng|恒|Héng|bền vững|constant
Hằng|姮|Héng|chị Hằng (Hằng Nga)|the moon goddess
Hạnh|幸|Xìng|hạnh phúc|happiness
Hạnh|杏|Xìng|hoa mơ|apricot
Hành|行|Xíng|đi, làm|act
Hào|豪|Háo|hào kiệt|heroic
Hảo|好|Hǎo|tốt|good
Hạo|浩|Hào|mênh mông|vast
Hạo|昊|Hào|bầu trời|sky
Hậu|厚|Hòu|nhân hậu|kind, generous
Hậu|后|Hòu|hoàng hậu|queen
Hiên|萱|Xuān|cỏ huyên|daylily
Hiến|献|Xiàn|cống hiến|dedicate
Hiền|贤|Xián|hiền tài|virtuous
Hiển|显|Xiǎn|hiển vinh|illustrious
Hiện|现|Xiàn|hiện ra|appear
Hiệp|侠|Xiá|hiệp sĩ|chivalrous
Hiệp|协|Xié|hợp sức|cooperate
Hiếu|孝|Xiào|hiếu thảo|filial
Hiểu|晓|Xiǎo|hiểu biết, bình minh|dawn, understand
Hinh|馨|Xīn|hương thơm|fragrance
Hoa|花|Huā|bông hoa|flower
Hoa|华|Huá|tinh hoa|splendid
Hòa|和|Hé|hòa bình|harmony
Hoà|和|Hé|hòa bình|harmony
Hóa|化|Huà|biến hóa|transform
Hoài|怀|Huái|hoài niệm|cherish
Hoan|欢|Huān|vui vẻ|joyful
Hoán|焕|Huàn|rực rỡ|shining
Hoàn|完|Wán|hoàn thiện|complete
Hoàn|环|Huán|vòng ngọc|ring
Hoàng|黄|Huáng|màu vàng|yellow
Hoàng|皇|Huáng|vua|emperor
Học|学|Xué|học|study
Hội|会|Huì|hội tụ|gather
Hồng|红|Hóng|màu hồng, đỏ|red
Hồng|鸿|Hóng|chim hồng|swan goose
Hợp|合|Hé|hòa hợp|unite
Huân|勋|Xūn|công huân|merit
Huấn|训|Xùn|dạy bảo|teach
Huệ|惠|Huì|ân huệ|kindness
Huệ|蕙|Huì|hoa huệ|orchid
Hùng|雄|Xióng|hùng mạnh|mighty
Hưng|兴|Xīng|hưng thịnh|prosper
Hương|香|Xiāng|hương thơm|fragrance
Hướng|向|Xiàng|hướng tới|toward
Hữu|友|Yǒu|bạn bè|friend
Hữu|有|Yǒu|có|have
Huy|辉|Huī|rực rỡ|brilliance
Huy|徽|Huī|huy hiệu|emblem
Huyền|玄|Xuán|huyền diệu|mysterious
Huyên|萱|Xuān|cỏ huyên|daylily
Huynh|兄|Xiōng|anh|elder brother
Kha|柯|Kē|cành cây|branch
Khả|可|Kě|có thể|able
Khải|凯|Kǎi|khải hoàn|triumphant
Khang|康|Kāng|an khang|healthy
Khanh|卿|Qīng|khanh (quan)|minister
Khánh|庆|Qìng|chúc mừng|celebrate
Khiêm|谦|Qiān|khiêm tốn|modest
Khoa|科|Kē|khoa học|science
Khôi|魁|Kuí|khôi ngô, đứng đầu|chief
Khuê|圭|Guī|ngọc khuê|jade tablet
Khuê|闺|Guī|khuê các|boudoir
Kiên|坚|Jiān|kiên cường|firm
Kiến|建|Jiàn|xây dựng|build
Kiệt|杰|Jié|hào kiệt|outstanding
Kiều|娇|Jiāo|kiều diễm|delicate, lovely
Kiều|乔|Qiáo|cao lớn|tall
Kim|金|Jīn|vàng|gold
Kính|敬|Jìng|kính trọng|respect
Kỳ|琪|Qí|ngọc quý|fine jade
Kỳ|奇|Qí|kỳ lạ|wonderful
Kỷ|纪|Jì|kỷ niệm, kỷ luật|record, discipline
Lạc|乐|Lè|vui vẻ|joy
Lai|来|Lái|đến|come
Lam|蓝|Lán|màu lam|blue
Lan|兰|Lán|hoa lan|orchid
Lâm|林|Lín|rừng|forest
Lâm|琳|Lín|ngọc đẹp|beautiful jade
Lân|麟|Lín|kỳ lân|qilin
Lập|立|Lì|đứng vững|stand, establish
Lễ|礼|Lǐ|lễ nghĩa|courtesy
Lệ|丽|Lì|đẹp|beautiful
Liên|莲|Lián|hoa sen|lotus
Liên|联|Lián|liên kết|unite
Liễu|柳|Liǔ|cây liễu|willow
Linh|灵|Líng|linh hoạt|clever, spirit
Linh|玲|Líng|tiếng ngọc|tinkling jade
Loan|鸾|Luán|chim loan|phoenix-like bird
Lộc|禄|Lù|bổng lộc|fortune
Lợi|利|Lì|lợi ích|benefit
Long|龙|Lóng|rồng|dragon
Luân|伦|Lún|luân lý|ethics
Luận|论|Lùn|bàn luận|discuss
Lực|力|Lì|sức mạnh|strength
Lương|良|Liáng|lương thiện|good
Lượng|亮|Liàng|sáng|bright
Lưu|留|Liú|lưu lại|remain
Ly|璃|Lí|lưu ly|glass, crystal
Lý|理|Lǐ|lý lẽ|reason
Mai|梅|Méi|hoa mai|plum blossom
Mạnh|孟|Mèng|đứng đầu|eldest
Mẫn|敏|Mǐn|nhanh nhẹn|quick, clever
Miên|绵|Mián|kéo dài|continuous
Minh|明|Míng|sáng suốt|bright, clear
Mơ|梦|Mèng|giấc mơ|dream
Mộng|梦|Mèng|giấc mơ|dream
Mỹ|美|Měi|đẹp|beautiful
Mĩ|美|Měi|đẹp|beautiful
Mi|薇|Wēi|hoa tường vi|rose
Mi|眉|Méi|lông mày|eyebrow
Mi|美|Měi|đẹp|beautiful
My|嵋|Méi|núi Nga My|Mount Emei
My|眉|Méi|lông mày|eyebrow
Na|娜|Nà|thướt tha|graceful
Nam|南|Nán|phương nam|south
Nga|娥|É|người đẹp|beauty
Ngà|牙|Yá|ngà voi|ivory
Ngân|银|Yín|bạc|silver
Nghi|仪|Yí|dáng vẻ|demeanor
Nghi|宜|Yí|thích hợp|suitable
Nghĩa|义|Yì|nghĩa khí|righteousness
Nghiêm|严|Yán|nghiêm trang|strict
Nghiệp|业|Yè|sự nghiệp|career
Ngọc|玉|Yù|ngọc|jade
Ngôn|言|Yán|lời nói|speech
Nguyên|元|Yuán|nguyên, đầu tiên|first, origin
Nguyên|原|Yuán|nguyên vẹn|original
Nguyện|愿|Yuàn|ước nguyện|wish
Nguyệt|月|Yuè|mặt trăng|moon
Nhã|雅|Yǎ|nhã nhặn|elegant
Nhạc|乐|Yuè|âm nhạc|music
Nhân|仁|Rén|nhân ái|benevolence
Nhàn|闲|Xián|nhàn hạ|leisurely
Nhật|日|Rì|mặt trời|sun
Nhi|儿|Ér|con trẻ|child
Nhiên|然|Rán|tự nhiên|natural
Nhu|柔|Róu|dịu dàng|gentle
Như|如|Rú|như ý|as one wishes
Nhung|绒|Róng|nhung|velvet
Ninh|宁|Níng|yên ổn|peaceful
Nữ|女|Nǚ|con gái|woman
Oanh|莺|Yīng|chim oanh|oriole
Phát|发|Fā|phát đạt|prosper
Phi|菲|Fēi|thơm, đẹp|fragrant
Phi|飞|Fēi|bay|fly
Phong|峰|Fēng|đỉnh núi|peak
Phong|风|Fēng|gió|wind
Phú|富|Fù|giàu có|wealthy
Phúc|福|Fú|phúc|blessing
Phước|福|Fú|phúc (Phúc đọc theo miền Nam)|blessing
Phụng|凤|Fèng|chim phượng|phoenix
Phượng|凤|Fèng|chim phượng|phoenix
Phương|芳|Fāng|hương thơm|fragrant
Phương|方|Fāng|phương hướng|direction
Quân|军|Jūn|quân đội|army
Quân|君|Jūn|người quân tử|gentleman, lord
Quang|光|Guāng|ánh sáng|light
Quảng|广|Guǎng|rộng lớn|broad
Quế|桂|Guì|cây quế|cassia
Quốc|国|Guó|đất nước|nation
Quý|贵|Guì|quý giá|precious
Quỳnh|琼|Qióng|ngọc quỳnh|fine jade
Quyên|娟|Juān|xinh đẹp|graceful
Quyền|权|Quán|quyền lực|power
Quyết|决|Jué|quyết đoán|decisive
Sang|昌|Chāng|hưng thịnh|prosperous
Sâm|森|Sēn|rừng rậm|dense forest
Sinh|生|Shēng|sự sống|life
Sĩ|士|Shì|kẻ sĩ|scholar
Sỹ|士|Shì|kẻ sĩ|scholar
Siêu|超|Chāo|siêu việt|surpass
Sơn|山|Shān|núi|mountain
Song|双|Shuāng|đôi|pair
Sương|霜|Shuāng|sương|frost
Tài|才|Cái|tài năng|talent
Tâm|心|Xīn|tấm lòng|heart
Tân|新|Xīn|mới|new
Tấn|晋|Jìn|tiến lên|advance
Tiên|仙|Xiān|tiên nữ|fairy
Tiến|进|Jìn|tiến bộ|progress
Tín|信|Xìn|chữ tín|trust
Tình|情|Qíng|tình cảm|affection
Tịnh|静|Jìng|yên tĩnh|quiet
Toàn|全|Quán|toàn vẹn|complete
Toản|钻|Zuàn|kim cương|diamond
Tôn|尊|Zūn|tôn quý|honored
Tú|秀|Xiù|ưu tú|elegant, outstanding
Tuấn|俊|Jùn|tuấn tú|handsome
Tuệ|慧|Huì|trí tuệ|wisdom
Tùng|松|Sōng|cây tùng|pine
Tường|祥|Xiáng|cát tường|auspicious
Tuyền|泉|Quán|suối|spring
Tuyết|雪|Xuě|tuyết|snow
Tư|思|Sī|suy nghĩ|thought
Tự|自|Zì|tự nhiên|self
Tước|爵|Jué|tước vị|title
Tâm|心|Xīn|tấm lòng|heart
Thạch|石|Shí|đá|stone
Thái|泰|Tài|yên ổn, to lớn|peaceful, grand
Thắm|深|Shēn|đậm sâu|deep
Thắng|胜|Shèng|chiến thắng|victory
Thanh|清|Qīng|trong sáng|clear, pure
Thanh|青|Qīng|màu xanh|green-blue
Thành|成|Chéng|thành công|success
Thành|诚|Chéng|chân thành|sincere
Thảo|草|Cǎo|cỏ|grass
Thế|世|Shì|thế giới, đời|world
Thi|诗|Shī|thơ|poetry
Thiên|天|Tiān|trời|heaven
Thiện|善|Shàn|lương thiện|kind
Thịnh|盛|Shèng|thịnh vượng|flourishing
Thoa|钗|Chāi|cây trâm|hairpin
Thông|聪|Cōng|thông minh|clever
Thu|秋|Qiū|mùa thu|autumn
Thư|书|Shū|sách|book
Thư|舒|Shū|thư thái|relaxed
Thuận|顺|Shùn|thuận lợi|smooth
Thục|淑|Shū|hiền thục|virtuous (woman)
Thùy|垂|Chuí|rủ xuống|hang down
Thuỳ|垂|Chuí|rủ xuống|hang down
Thủy|水|Shuǐ|nước|water
Thuỷ|水|Shuǐ|nước|water
Thúy|翠|Cuì|xanh biếc|emerald
Thuý|翠|Cuì|xanh biếc|emerald
Thương|苍|Cāng|xanh thẳm|azure
Thường|常|Cháng|bình thường, lâu dài|constant
Thy|诗|Shī|thơ|poetry
Trà|茶|Chá|trà|tea
Trâm|簪|Zān|cây trâm|hairpin
Trân|珍|Zhēn|quý báu|precious
Trang|妆|Zhuāng|trang điểm|adorn
Trang|庄|Zhuāng|trang nghiêm|dignified
Trí|智|Zhì|trí tuệ|wisdom
Triết|哲|Zhé|triết lý|philosophy
Trinh|贞|Zhēn|trinh tiết, trung trinh|chaste, loyal
Trọng|重|Zhòng|coi trọng|value
Trúc|竹|Zhú|cây trúc|bamboo
Trung|忠|Zhōng|trung thành|loyal
Trung|中|Zhōng|ở giữa|middle
Trường|长|Cháng|dài lâu|long
Tuân|荀|Xún|họ Tuân|Xun
Uy|威|Wēi|uy nghiêm|majestic
Uyên|渊|Yuān|uyên thâm|profound
Uyên|鸳|Yuān|chim uyên ương|mandarin duck
Uyển|婉|Wǎn|uyển chuyển|graceful
Vân|云|Yún|mây|cloud
Vân|芸|Yún|cỏ thơm|fragrant herb
Vi|薇|Wēi|hoa tường vi|rose
Vĩ|伟|Wěi|vĩ đại|great
Vỹ|伟|Wěi|vĩ đại|great
Việt|越|Yuè|vượt qua; nước Việt|surpass; Viet
Viên|圆|Yuán|tròn đầy|round, complete
Vinh|荣|Róng|vinh quang|glory
Vịnh|咏|Yǒng|ngâm vịnh|chant
Vũ|武|Wǔ|võ, mạnh mẽ|martial
Vũ|宇|Yǔ|vũ trụ|universe
Vũ|雨|Yǔ|mưa|rain
Võ|武|Wǔ|võ|martial
Vương|王|Wáng|vua|king
Vượng|旺|Wàng|thịnh vượng|prosperous
Vy|薇|Wēi|hoa tường vi|rose
Xoan|楝|Liàn|cây xoan|chinaberry
Xuân|春|Chūn|mùa xuân|spring
Xuyên|川|Chuān|dòng sông|river
Ý|意|Yì|ý nghĩa|meaning, intention
Yên|嫣|Yān|tươi đẹp|charming
Yên|安|Ān|yên bình|peaceful
Yến|燕|Yàn|chim yến|swallow
Hai|二|Èr|số hai (tên gọi theo thứ)|two
Ba|三|Sān|số ba (tên gọi theo thứ)|three
Tư|四|Sì|số bốn (tên gọi theo thứ)|four
Năm|五|Wǔ|số năm (tên gọi theo thứ)|five
Sáu|六|Liù|số sáu (tên gọi theo thứ)|six
Bảy|七|Qī|số bảy (tên gọi theo thứ)|seven
Tám|八|Bā|số tám (tên gọi theo thứ)|eight
Chín|九|Jiǔ|số chín (tên gọi theo thứ)|nine
Mười|十|Shí|số mười (tên gọi theo thứ)|ten
Giáp|甲|Jiǎ|đứng đầu|first
Kiên|坚|Jiān|kiên cường|firm, steadfast
Kiên|建|Jiàn|xây dựng|build
Trí|智|Zhì|trí tuệ|wisdom
Trí|志|Zhì|chí hướng|ambition
Bông|花|Huā|bông hoa|flower
Nụ|蕾|Lěi|nụ hoa|flower bud
Mận|李|Lǐ|quả mận|plum
Cam|柑|Gān|quả cam|tangerine
Lụa|绸|Chóu|lụa|silk
Thơm|香|Xiāng|thơm|fragrant
Tươi|鲜|Xiān|tươi|fresh
Lành|善|Shàn|hiền lành|kind
Bé|小|Xiǎo|nhỏ|little
Út|幼|Yòu|nhỏ nhất|youngest
Sen|莲|Lián|hoa sen|lotus
Ngoan|乖|Guāi|ngoan|well-behaved
Vàng|金|Jīn|vàng|gold
Bạc|银|Yín|bạc|silver
Dịu|柔|Róu|dịu dàng|gentle
Ngát|馨|Xīn|thơm ngát|fragrant
Vui|乐|Lè|vui|happy
Mừng|喜|Xǐ|vui mừng|joy
Mến|爱|Ài|yêu mến|fond
Thương|爱|Ài|yêu thương|love
Xinh|美|Měi|xinh đẹp|pretty
Sáng|明|Míng|sáng|bright
Hoà|和|Hé|hòa bình|harmony
Đắc|得|Dé|đạt được|attain
Đoàn|团|Tuán|đoàn kết|unite
Khắc|克|Kè|khắc phục|overcome
Khiết|洁|Jié|trong sạch|pure
Khoan|宽|Kuān|khoan dung|tolerant
Khương|姜|Jiāng|gừng|ginger
Lĩnh|岭|Lǐng|núi|ridge
Lĩnh|领|Lǐng|lĩnh đạo|lead
Liêm|廉|Lián|liêm chính|honest
Lịch|历|Lì|lịch sử, trải qua|experience
Luyến|恋|Liàn|quyến luyến|attached
Luyện|炼|Liàn|rèn luyện|temper
Nghị|毅|Yì|cương nghị|resolute
Nghị|议|Yì|nghị luận|discuss
Ngộ|悟|Wù|giác ngộ|realize
Nhạn|雁|Yàn|chim nhạn|wild goose
Nhuận|润|Rùn|tươi nhuận|moist, enrich
Phấn|奋|Fèn|phấn đấu|strive
Phổ|普|Pǔ|phổ biến|universal
Tạo|造|Zào|sáng tạo|create
Thạc|硕|Shuò|to lớn|large
Thăng|升|Shēng|thăng tiến|rise
Thìn|辰|Chén|giờ Thìn, ngôi sao|dragon (zodiac)
Thoại|话|Huà|lời nói|speech
Thơ|诗|Shī|thơ|poetry
Thức|识|Shí|hiểu biết|knowledge
Thực|实|Shí|chân thực|honest, real
Toại|遂|Suì|toại nguyện|fulfilled
Trạch|泽|Zé|ân trạch|grace
Tráng|壮|Zhuàng|cường tráng|strong
Trực|直|Zhí|chính trực|upright
Từ|慈|Cí|từ bi|compassion
Tuyển|选|Xuǎn|tuyển chọn|select
Ước|约|Yuē|ước hẹn|promise
Vĩnh|永|Yǒng|vĩnh cửu|eternal
Viễn|远|Yuǎn|xa xôi|far
Xương|昌|Chāng|xương thịnh|prosperous
Hoành|宏|Hóng|to lớn|grand
Thiệu|绍|Shào|nối tiếp|continue
Thiều|韶|Sháo|tươi đẹp|beautiful
Nhất|一|Yī|số một|one
Hưởng|享|Xiǎng|hưởng thụ|enjoy
Hiệu|效|Xiào|hiệu quả|effect
Khuyên|劝|Quàn|khuyên nhủ|advise
Tuyến|线|Xiàn|đường|line
Lan|岚|Lán|khí núi|mountain mist
Phượng|凤|Fèng|chim phượng|phoenix
Huyền|炫|Xuàn|rực rỡ|dazzling
Bằng|冯|Féng|(theo âm Phùng)|Feng
Cảnh|境|Jìng|cảnh giới|realm
Châu|洲|Zhōu|châu lục|continent
Chính|征|Zhēng|chinh|march
Diễn|演|Yǎn|biểu diễn|perform
Duẩn|笋|Sǔn|măng|bamboo shoot
Đính|订|Dìng|đính ước|agree
Gấm|锦|Jǐn|gấm|brocade
Giao|娇|Jiāo|kiều diễm|lovely
Hải|海|Hǎi|biển|sea
Hằng|姮|Héng|chị Hằng|moon goddess
Hiên|轩|Xuān|hiên ngang|lofty
Hoạt|活|Huó|linh hoạt|lively
Hồng|宏|Hóng|to lớn|grand
Hùng|熊|Xióng|con gấu|bear
Kế|继|Jì|kế thừa|inherit
Khiêm|谦|Qiān|khiêm tốn|modest
Kiệt|杰|Jié|hào kiệt|outstanding
Lâm|霖|Lín|mưa lành|timely rain
Lệ|丽|Lì|đẹp|beautiful
Lực|力|Lì|sức mạnh|strength
Mạnh|猛|Měng|mạnh mẽ|fierce
Mẫn|敏|Mǐn|nhanh nhẹn|quick, clever
Minh|铭|Míng|khắc ghi|engrave
Nam|男|Nán|con trai|man
Ngân|垠|Yín|bờ cõi|boundary
Ngạn|岸|Àn|bờ|shore
Ngọ|午|Wǔ|giờ Ngọ|noon (zodiac horse)
Nhung|茸|Róng|nhung non|soft
Nương|娘|Niáng|nàng|maiden
Phát|发|Fā|phát đạt|prosper
Phú|赋|Fù|thiên phú|endow
Quyên|鹃|Juān|chim đỗ quyên|cuckoo
Sa|沙|Shā|cát|sand
Sinh|笙|Shēng|đàn sênh|reed pipe
Tâm|芯|Xīn|nhụy|core
Thạnh|盛|Shèng|thịnh vượng (đọc miền Nam)|flourishing
Thanh|声|Shēng|âm thanh|sound
Thảo|操|Cāo|tiết tháo|integrity
Thắm|深|Shēn|đậm|deep
Thiên|千|Qiān|nghìn|thousand
Thủy|瑞|Ruì|điềm lành|auspicious
Thụy|瑞|Ruì|điềm lành|auspicious
Thuỵ|瑞|Ruì|điềm lành|auspicious
Tiệp|捷|Jié|nhanh, thắng|swift, victory
Tịnh|净|Jìng|trong sạch|pure
Tòng|从|Cóng|theo|follow
Trang|装|Zhuāng|trang phục|attire
Trung|仲|Zhòng|thứ hai, ở giữa|middle
Tú|宿|Xiù|tinh tú|constellation
Tuấn|骏|Jùn|ngựa tốt|fine horse
Tùng|从|Cóng|theo|follow
Tường|翔|Xiáng|bay lượn|soar
Văn|闻|Wén|nghe, danh tiếng|renown
Vy|维|Wéi|duy trì|maintain
Xuyến|钏|Chuàn|vòng tay|bracelet
Yên|烟|Yān|khói|mist
"""

def parse(block):
    out = {}
    for line in block.strip().splitlines():
        s, h, p, vi, en = [x.strip() for x in line.split("|")]
        key = unicodedata.normalize("NFC", s.lower())
        lst = out.setdefault(key, [])
        if not any(x[0] == h for x in lst): lst.append([h, p, vi, en])
    return out

def norm_hv(t):  # chuẩn hoá cách bỏ dấu kiểu cũ (hoà → hòa) để so khớp
    t = unicodedata.normalize("NFC", t.lower().strip())
    for a, b in [("oà","òa"),("oá","óa"),("oả","ỏa"),("oã","õa"),("oạ","ọa"),("oè","òe"),("oé","óe"),("oẻ","ỏe"),("oẽ","õe"),("oẹ","ọe"),("uỳ","ùy"),("uý","úy"),("uỷ","ủy"),("uỹ","ũy"),("uỵ","ụy")]:
        if t.endswith(a): t = t[:-len(a)] + b
    return t

sur, giv = parse(SURNAMES), parse(GIVEN)
for d in (sur, giv):
    for k in list(d):
        n = norm_hv(k)
        if n != k: d.setdefault(n, d[k])

# Dự phòng: chữ HSK có cùng âm Hán Việt, cấp thấp trước (tối đa 5 chữ mỗi âm)
chars = json.load(open(os.path.join(ROOT, "app/data/chars.json"), encoding="utf-8"))["chars"]
hv = {}
for c, v in sorted(chars.items(), key=lambda x: x[1].get("L", 9) or 9):
    for r in re.split(r"[,;/ ]+", v.get("hv") or ""):
        r = norm_hv(r)
        if not r or not v.get("py"): continue
        lst = hv.setdefault(r, [])
        if len(lst) < 5: lst.append([c, v["py"], (v.get("m") or "").split(";")[0].strip()[:40], ""])

# Âm chưa có chữ HSK nào: lấy chữ ngoài HSK (app/data/cc) để họ tên hiếm vẫn có chữ (tối đa 6 chữ mỗi âm).
# Âm đã có chữ HSK thì không thêm, để tránh chữ hiếm hoặc chữ phồn thể chen vào danh sách lựa chọn.
has_hsk = set(hv)
for i in range(8):
    cc = json.load(open(os.path.join(ROOT, f"app/data/cc/{i}.json"), encoding="utf-8"))
    for c, v in cc.items():
        if not ("\u4e00" <= c <= "\u9fff") or not v.get("py") or not v.get("hv"): continue
        m = (v.get("m") or "").split(";")[0].strip()[:40]
        vi_m = m if re.search(r"[^\x00-\x7f]", m) else ""
        for r in re.split(r"[,;/ ]+", v["hv"]):
            r = norm_hv(r)
            if not r or r in has_hsk: continue
            lst = hv.setdefault(r, [])
            if len(lst) < 6 and not any(x[0] == c for x in lst): lst.append([c, v["py"].split(",")[0].strip(), vi_m, "" if vi_m else m])

out = {"src": "Tự soạn theo âm Hán Việt; tham khảo trungtamhoavan.com", "sur": sur, "giv": giv, "hv": hv}
p = os.path.join(ROOT, "app/data/names.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(sur), "họ,", len(giv), "tên,", len(hv), "âm Hán Việt dự phòng,", os.path.getsize(p), "byte")
