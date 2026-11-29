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
Hoa|华|Huá|tinh hoa|splendid
Hoa|花|Huā|bông hoa|flower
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
Phong|风|Fēng|gió|wind
Phong|峰|Fēng|đỉnh núi|peak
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
Vũ|宇|Yǔ|vũ trụ|universe
Vũ|雨|Yǔ|mưa|rain
Vũ|武|Wǔ|võ|martial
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

out = {"src": "Tự soạn theo âm Hán Việt; tham khảo trungtamhoavan.com", "sur": sur, "giv": giv, "hv": hv}
p = os.path.join(ROOT, "app/data/names.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(sur), "họ,", len(giv), "tên,", len(hv), "âm Hán Việt dự phòng,", os.path.getsize(p), "byte")
