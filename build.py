# -*- coding: utf-8 -*-
used = {}
NAV = [("index", "Trang chủ"), ("about", "Đất nước Nhật Bản"), ("clothing", "Trang phục"),
       ("cuisine", "Ẩm thực"), ("festivals", "Lễ hội"), ("arts", "Nghệ thuật"), ("travel", "Du lịch")]
FONTS = "https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600&family=Noto+Serif+JP:wght@400&family=Playfair+Display:ital,wght@0,500;0,700;1,400&display=swap"


def fig(n, alt, c=""):
    used[n] = alt
    return f'<figure class="fig {c} reveal"><img src="assets/images/{n}" alt="{alt}" loading="lazy"></figure>'


def sec(kick, title, inner, c=""):
    return f'<section class="sec {c}"><div class="wrap"><p class="kick">{kick}</p><h2 class="reveal">{title}</h2>{inner}</div></section>'


def split(img, alt, txt, rev=False, c=""):
    return f'<div class="split {"rev" if rev else ""}" style="margin-top:2.5rem">{fig(img, alt, c)}<div class="txt reveal">{txt}</div></div>'


def cards(items):
    return '<div class="grid">' + "".join(
        f'<a class="card reveal" href="{h}">{fig(i, a)}<h3>{t}</h3><p>{d}</p><span class="more">Khám phá</span></a>'
        for h, i, a, t, d in items) + '</div>'


def facts(items):
    return '<dl class="facts">' + "".join(f'<div class="reveal"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in items) + '</dl>'


def lst(items):
    return '<ul class="list">' + "".join(f'<li><b>{k}.</b> {v}</li>' for k, v in items) + '</ul>'


def hero(img, alt, small, h1, sub, cta="", page=True):
    used[img] = alt
    return (f'<header class="hero {"page" if page else ""}"><figure class="fig"><img src="assets/images/{img}" alt="{alt}"></figure>'
            f'<div class="wrap"><div class="in"><p class="small">{small}</p><h1>{h1}</h1><p class="sub">{sub}</p>{cta}</div></div></header>')


def page(f, title, desc, heroh, body, rel):
    links = "".join(f'<li><a href="{h}.html"{" aria-current=\"page\"" if h == f else ""}>{t}</a></li>' for h, t in NAV)
    flinks = "".join(f'<li><a href="{h}.html">{t}</a></li>' for h, t in NAV)
    rl = "".join(f'<a href="{h}.html">{t}</a>' for h, t in rel)
    html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | JAPAN CULTURE</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="css/style.css">
<noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
</head>
<body class="p-{f}">
<a class="skip" href="#main">Bỏ qua điều hướng</a>
<div class="nav" role="banner"><div class="wrap">
<a class="logo" href="index.html" aria-label="JAPAN - về trang chủ">JAPAN</a>
<button class="burger" aria-label="Mở menu" aria-expanded="false" aria-controls="menu"><span></span></button>
<nav aria-label="Điều hướng chính"><ul id="menu">{links}</ul></nav>
</div></div>
{heroh}
<main id="main">
{body}
<section class="related"><div class="wrap"><p class="kick">Tiếp tục khám phá</p>{rl}</div></section>
</main>
<footer><div class="wrap">
<div><h2>JAPAN CULTURE</h2><p>A JOURNEY THROUGH JAPANESE CULTURE &amp; TRADITION</p></div>
<nav aria-label="Chân trang"><ul>{flinks}</ul></nav>
<div><p>Môn học: Tin học 12<br>Năm học: 2026–2027<br>Người thực hiện: [Họ và tên]<br>Lớp: [Lớp]</p></div>
<small>Ảnh minh họa cần được thay bằng ảnh có giấy phép sử dụng (Unsplash, Pexels, Wikimedia Commons) và ghi rõ nguồn.</small>
</div></footer>
<button id="top" aria-label="Lên đầu trang">↑</button>
<script src="js/main.js"></script>
</body>
</html>'''
    open(f + ".html", "w", encoding="utf-8").write(html)


# ---------- INDEX ----------
H = hero("hero-home.jpg", "Núi Phú Sĩ, hồ Kawaguchiko và hoa anh đào mùa xuân", "JAPAN CULTURE", "JAPAN",
         "THE LAND OF THE RISING SUN<br><span style='font-size:.8em'>Discover the beauty of Japanese culture, traditions and timeless elegance.</span>",
         '<a class="btn" href="#explore">EXPLORE JAPAN</a>', page=False)
B = f'''<section class="sec" style="border:0"><div class="wrap cols">
<div><p class="kick">A country where tradition meets modernity</p><h2 class="reveal">WELCOME TO JAPAN</h2><p class="jp" lang="ja">日本</p></div>
<div class="reveal lead"><p>Nhật Bản – đất nước mặt trời mọc – là nơi hội tụ những giá trị văn hóa lâu đời, nghệ thuật tinh tế và nhịp sống hiện đại. Từ vẻ đẹp thanh tao của hoa anh đào, những bộ Kimono truyền thống đến nền ẩm thực đặc sắc và các lễ hội rực rỡ, mỗi nét văn hóa đều góp phần tạo nên bản sắc riêng của quốc gia này.</p>
<p>Website JAPAN CULTURE sẽ đưa bạn khám phá những nét đẹp độc đáo trong văn hóa, lịch sử và đời sống của người dân Nhật Bản.</p></div></div></section>
<div id="explore"></div>
{sec("Explore Japanese culture", "Khám phá văn hóa Nhật Bản", cards([
    ("clothing.html", "kimono.jpg", "Phụ nữ mặc Kimono truyền thống", "Traditional Clothing", "Khám phá vẻ đẹp trang phục truyền thống Nhật Bản."),
    ("cuisine.html", "sushi-ramen.jpg", "Sushi và Ramen Nhật Bản", "Japanese Cuisine", "Tìm hiểu tinh hoa ẩm thực xứ sở hoa anh đào."),
    ("festivals.html", "festival.jpg", "Lễ hội truyền thống Nhật Bản", "Japanese Festivals", "Khám phá những lễ hội đặc sắc quanh năm."),
    ("arts.html", "tea-origami.jpg", "Trà đạo và Origami", "Art &amp; Customs", "Tìm hiểu nghệ thuật và phong tục Nhật Bản.")]), "alt")}
{sec("Japanese aesthetics", "Cái đẹp trong từng chi tiết", split("matcha.jpg", "Một tách Matcha và dụng cụ trà đạo", '<p class="lead">Vẻ đẹp Nhật Bản không chỉ nằm ở những công trình kiến trúc hay cảnh sắc thiên nhiên mà còn hiện diện trong từng chi tiết của đời sống: một tách Matcha, một cành hoa được sắp đặt tinh tế hay những nghi thức truyền thống được gìn giữ qua nhiều thế hệ.</p><p><a class="btn dark" href="arts.html" style="margin-top:1.5rem">TÌM HIỂU THÊM</a></p>', c="tall"))}
{sec("Travel highlights", "Những điểm đến nổi bật", cards([
    ("travel.html#fuji", "fuji.jpg", "Núi Phú Sĩ", "Mount Fuji", "Ngọn núi cao nhất Nhật Bản, biểu tượng thiêng liêng của đất nước."),
    ("travel.html#kyoto", "kyoto.jpg", "Đền Fushimi Inari ở Kyoto", "Kyoto", "Cố đô với đền chùa, phố cổ và những nghi thức truyền thống."),
    ("travel.html#tokyo", "tokyo.jpg", "Toàn cảnh Tokyo", "Tokyo", "Thủ đô năng động, nơi truyền thống giao hòa với công nghệ."),
    ("travel.html#osaka", "osaka.jpg", "Lâu đài Osaka", "Osaka", "Thành phố của ẩm thực đường phố và tinh thần cởi mở.")]))}
<section class="quote"><blockquote class="reveal">“Tradition is not the worship of ashes, but the preservation of fire.”</blockquote></section>'''
page("index", "Trang chủ", "JAPAN CULTURE – hành trình khám phá văn hóa và truyền thống Nhật Bản: trang phục, ẩm thực, lễ hội, nghệ thuật và du lịch.",
     H, B, [("about", "Đất nước Nhật Bản"), ("travel", "Du lịch Nhật Bản")])

# ---------- ABOUT ----------
H = hero("hero-about.jpg", "Núi Phú Sĩ phía sau hồ nước phẳng lặng", "DISCOVER JAPAN", "Đất nước Nhật Bản", "Quần đảo nằm ở rìa tây Thái Bình Dương.")
B = sec("Giới thiệu chung", "Một quần đảo, bốn đảo lớn", f'''<p class="lead reveal">Nhật Bản là quốc gia đảo ở Đông Á, trải dài theo hình cánh cung ở phía tây Thái Bình Dương, gồm hàng nghìn đảo lớn nhỏ.</p>
{facts([("Vị trí", "Đông Á, giáp Thái Bình Dương, Biển Nhật Bản"), ("Bốn đảo lớn", "Hokkaido, Honshu, Shikoku, Kyushu"), ("Thủ đô", "Tokyo"), ("Ngôn ngữ", "Tiếng Nhật"), ("Tiền tệ", "Yên Nhật (JPY)"), ("Quốc kỳ", "Hinomaru: nền trắng, hình tròn đỏ ở giữa")])}
{split("map.jpg", "Bản đồ Nhật Bản với bốn đảo chính", "<p>Honshu là đảo lớn nhất, nơi tập trung Tokyo, Kyoto và Osaka. Hokkaido nằm ở cực bắc với khí hậu lạnh, Kyushu ở phía nam ấm áp, còn Shikoku là hòn đảo nhỏ nhất trong bốn đảo lớn.</p><p>Địa hình phần lớn là đồi núi, dân cư tập trung nhiều ở các đồng bằng ven biển.</p>")}''')
B += sec("Lịch sử và bản sắc", "Từ thời Jōmon đến Nhật Bản hiện đại", f'''<div class="cols"><div>{lst([("Jōmon – Yayoi", "những cư dân và nền văn hóa sơ khai, xuất hiện nghề trồng lúa nước"), ("Nara – Heian (710–1185)", "tiếp thu mạnh văn hóa Trung Hoa, hình thành chữ Kana và văn học cung đình; Kyoto là kinh đô từ năm 794"), ("Samurai (cuối thế kỷ XII – 1868)", "quyền lực thuộc về các Shogun; thời Edo (1603–1868) kéo dài hòa bình, văn hóa thị dân phát triển"), ("Minh Trị (từ 1868)", "canh tân đất nước, mở cửa và hiện đại hóa nhanh chóng")])}</div>
<div class="reveal txt"><p>Thần đạo (Shintō) tôn thờ các vị thần của tự nhiên (kami), còn Phật giáo du nhập từ thế kỷ VI. Hai tôn giáo cùng tồn tại, thể hiện trong lễ hội, đền chùa và lối sống của người Nhật.</p><p>Ngày nay, Nhật Bản là nơi truyền thống và hiện đại cùng hiện diện: người ta mặc Kimono đi lễ chùa nhưng cũng đi tàu cao tốc Shinkansen.</p></div></div>''', "alt")
B += sec("Con người Nhật Bản", "Kỷ luật, trách nhiệm và ý thức cộng đồng", cards([("culture", "", "", "", "")][:0]) + facts([("Kỷ luật", "Tuân thủ quy tắc chung, làm việc cẩn thận, kiên trì."), ("Đúng giờ", "Coi trọng thời gian của người khác; tàu xe và cuộc hẹn rất chính xác."), ("Trách nhiệm", "Hoàn thành công việc được giao với tinh thần nghiêm túc."), ("Cúi chào", "Cách chào hỏi, cảm ơn và xin lỗi thể hiện sự tôn trọng."), ("Cộng đồng", "Ưu tiên sự hài hòa chung, giữ gìn trật tự và vệ sinh nơi công cộng.")]))
B += sec("Biểu tượng Nhật Bản", "Bốn hình ảnh quen thuộc", '<div class="grid">' + "".join(
    f'<div class="reveal">{fig(i, a, "sq")}<h3 style="margin-top:1rem">{t}</h3><p>{d}</p></div>' for i, a, t, d in [
        ("sakura.jpg", "Hoa anh đào nở rộ", "Hoa anh đào", "Biểu tượng của vẻ đẹp mong manh và sự đổi thay theo mùa."),
        ("fuji2.jpg", "Núi Phú Sĩ phủ tuyết", "Núi Phú Sĩ", "Cao 3.776 m, được UNESCO ghi danh là di sản văn hóa năm 2013."),
        ("torii.jpg", "Cổng torii đỏ", "Cổng Torii", "Cổng đánh dấu ranh giới giữa đời thường và không gian linh thiêng của đền Thần đạo."),
        ("crane.jpg", "Chim hạc Nhật Bản", "Chim hạc", "Tượng trưng cho sự trường thọ và may mắn; gắn với truyền thống gấp nghìn con hạc giấy.")]) + '</div>', "alt")
page("about", "Đất nước Nhật Bản", "Tìm hiểu vị trí địa lý, lịch sử, con người và những biểu tượng văn hóa của Nhật Bản.", H, B, [("clothing", "Trang phục"), ("festivals", "Lễ hội")])

# ---------- CLOTHING ----------
H = hero("hero-clothing.jpg", "Người phụ nữ mặc Kimono giữa khung cảnh Nhật Bản", "THE ART OF JAPANESE CLOTHING", "Nghệ thuật trang phục", "Mỗi đường may là một câu chuyện về mùa, về lễ nghi và thẩm mỹ.")
B = sec("Kimono", "Kimono – “vật để mặc”", split("kimono-portrait.jpg", "Chân dung phụ nữ mặc Kimono", '''<p>Từ “Kimono” nghĩa là “thứ để mặc”. Kimono phát triển từ thời Heian và định hình dáng vẻ quen thuộc vào thời Edo. Trang phục có dáng chữ T, vạt áo phải đè lên vạt trái, giữ cố định bằng <b>obi</b> (thắt lưng).</p>
<p>Chất liệu truyền thống là lụa, ngoài ra có cotton, len, vải tổng hợp. Họa tiết thường lấy cảm hứng từ thiên nhiên: hoa anh đào, hạc, sóng nước, tùng – trúc – mai. Kimono được mặc trong lễ cưới, lễ thành nhân (Seijin-shiki), lễ tốt nghiệp, lễ năm mới và trà đạo.</p>'''))
B += sec("Yukata", "Yukata – nhẹ nhàng cho mùa hè", split("yukata.jpg", "Yukata trong lễ hội mùa hè", '''<p>Yukata là kiểu kimono đơn giản, thường may bằng cotton, không có lớp lót nên mát và dễ mặc. Khác với Kimono lụa dùng cho các dịp trang trọng, Yukata mang tính thường nhật hơn, hay xuất hiện trong lễ hội mùa hè, xem pháo hoa và ở các suối nước nóng (onsen).</p>''', True), "alt")
B += sec("Phụ kiện truyền thống", "Những chi tiết hoàn thiện bộ trang phục", facts([("Geta", "Guốc gỗ có hai “răng”, thường đi cùng Yukata."), ("Zori", "Dép quai phẳng, trang trọng hơn, đi với Kimono."), ("Kanzashi", "Trâm cài tóc, thường làm thủ công theo mùa."), ("Obi", "Thắt lưng bản rộng, thắt thành nhiều kiểu nơ khác nhau.")]))
B += sec("Giá trị văn hóa", "Trang phục như một ngôn ngữ", '<p class="lead reveal">Cách chọn màu, họa tiết và kiểu thắt obi thể hiện mùa, tuổi tác và dịp sử dụng. Dù ít mặc hằng ngày, Kimono vẫn là biểu tượng gắn kết người Nhật với truyền thống của mình.</p>', "alt")
page("clothing", "Trang phục truyền thống", "Tìm hiểu Kimono, Yukata, Geta, Zori, Kanzashi và giá trị văn hóa của trang phục truyền thống Nhật Bản.", H, B, [("cuisine", "Ẩm thực"), ("festivals", "Lễ hội")])

# ---------- CUISINE ----------
H = hero("hero-cuisine.jpg", "Bàn ăn Nhật Bản với nhiều món truyền thống", "THE ART OF JAPANESE CUISINE", "Nghệ thuật ẩm thực", "Tươi, theo mùa và tinh tế trong cách bày biện.")
dishes = [("sushi.jpg", "Sushi", "Cơm trộn giấm kết hợp hải sản hoặc rau củ.", "Gạo, giấm, cá, rong biển nori.", "Cân bằng vị chua nhẹ của cơm với độ tươi của nguyên liệu."),
          ("ramen.jpg", "Ramen", "Mì trong nước dùng đậm đà, món có nguồn gốc chịu ảnh hưởng ẩm thực Trung Hoa.", "Mì, nước dùng, thịt, trứng, hành.", "Mỗi vùng có kiểu nước dùng riêng: shoyu, miso, shio, tonkotsu."),
          ("tempura.jpg", "Tempura", "Hải sản và rau củ chiên trong lớp bột mỏng.", "Tôm, rau củ, bột mì, nước tương chấm.", "Vỏ giòn nhẹ, không ngấy."),
          ("sashimi.jpg", "Sashimi", "Cá hoặc hải sản tươi thái lát, ăn không kèm cơm.", "Cá hồi, cá ngừ, wasabi, nước tương.", "Đề cao độ tươi và kỹ thuật cắt."),
          ("wagashi.jpg", "Wagashi", "Bánh ngọt truyền thống, thường dùng với trà.", "Đậu đỏ, bột gạo, đường.", "Hình dáng và màu sắc phản ánh mùa trong năm.")]
D = "".join(f'<div class="dish">{fig(i, "Món " + n, "")}<div class="reveal"><h3>{n}</h3><p>{g}</p><dl><dt>Nguyên liệu cơ bản</dt><dd>{ng}</dd><dt>Đặc điểm nổi bật</dt><dd>{dd}</dd></dl></div></div>' for i, n, g, ng, dd in dishes)
B = sec("Đặc trưng", "Bốn nguyên tắc của bàn ăn Nhật", facts([("Nguyên liệu tươi", "Ưu tiên độ tươi, giữ vị tự nhiên."), ("Tính mùa vụ", "Mỗi mùa có nguyên liệu và món ăn riêng."), ("Cách trình bày", "Chú ý màu sắc, bố cục, chén đĩa."), ("Cân bằng", "Hài hòa giữa dinh dưỡng và hương vị.")]))
B += sec("Các món ăn", "Năm món tiêu biểu", D, "alt")
B += sec("Washoku", "Washoku – di sản UNESCO", '<p class="lead reveal">Washoku là văn hóa ẩm thực truyền thống của người Nhật, gắn với sự tôn trọng thiên nhiên và tinh thần chia sẻ bữa ăn trong gia đình, cộng đồng. Năm 2013, UNESCO đã ghi danh Washoku vào Danh sách di sản văn hóa phi vật thể của nhân loại.</p>')
B += sec("Văn hóa thưởng thức", "Phép lịch sự trong bữa ăn", lst([("Itadakimasu", "câu nói trước bữa ăn, thể hiện lòng biết ơn với thức ăn và người chuẩn bị"), ("Gochisousama deshita", "câu nói sau bữa ăn để cảm ơn"), ("Dùng đũa", "không cắm đũa thẳng đứng vào bát cơm, không chuyền thức ăn từ đũa sang đũa"), ("Ứng xử", "ăn uống gọn gàng, trân trọng thức ăn, không bỏ phí")]), "alt")
page("cuisine", "Ẩm thực Nhật Bản", "Khám phá Sushi, Ramen, Tempura, Sashimi, Wagashi, Washoku và văn hóa thưởng thức bữa ăn Nhật Bản.", H, B, [("festivals", "Lễ hội"), ("travel", "Du lịch")])

# ---------- FESTIVALS ----------
H = hero("hero-festivals.jpg", "Lễ hội truyền thống với lồng đèn Nhật Bản", "FESTIVALS OF JAPAN", "Lễ hội của Nhật Bản", "Bốn mùa, bốn nhịp sống cộng đồng.")
def ev(when, i, a, t, p): return f'<article><div class="reveal"><p class="when">{when}</p><h3>{t}</h3>{p}</div>{fig(i, a)}</article>'
B = sec("Dòng thời gian", "Bốn lễ hội tiêu biểu", '<div class="tl">' +
    ev("Mùa xuân · cuối tháng 3 – đầu tháng 4", "hanami.jpg", "Người dân ngắm hoa anh đào", "Hanami", "<p>Hanami là lễ ngắm hoa anh đào. Thời điểm hoa nở thay đổi theo vùng, thường từ cuối tháng 3 đến đầu tháng 4. Mọi người dã ngoại dưới tán hoa, ăn uống và trò chuyện. Hoa nở rồi tàn nhanh nhắc người ta trân trọng khoảnh khắc hiện tại.</p>") +
    ev("Mùa hè · 7 tháng 7", "tanabata.jpg", "Cành tre treo giấy điều ước Tanzaku", "Tanabata", "<p>Lễ hội gắn với truyền thuyết về Orihime và Hikoboshi, hai người chỉ được gặp nhau mỗi năm một lần. Người dân viết điều ước lên giấy Tanzaku và treo lên cành tre cùng các đồ trang trí nhiều màu.</p>") +
    ev("Tháng 7 · Kyoto", "gion.jpg", "Đoàn xe kiệu của lễ hội Gion Matsuri ở Kyoto", "Gion Matsuri", "<p>Một trong những lễ hội nổi tiếng nhất Nhật Bản, tổ chức tại Kyoto, gắn với đền Yasaka và có từ nhiều thế kỷ trước. Điểm nhấn là các đoàn xe kiệu lớn được trang hoàng công phu diễu hành qua phố.</p>") +
    ev("Tháng 8 · nhiều nơi", "obon.jpg", "Lồng đèn và điệu múa Bon Odori", "Obon", "<p>Dịp tưởng nhớ tổ tiên, khi người Nhật về quê, thăm mộ và thắp đèn đón linh hồn. Bon Odori là điệu múa tập thể diễn ra ở sân đền, công viên trong những đêm Obon.</p>") + '</div>')
B += sec("Ý nghĩa", "Lễ hội trong đời sống Nhật Bản", '<p class="lead reveal">Lễ hội gắn kết cộng đồng, truyền lại phong tục cho thế hệ sau và giúp con người cảm nhận nhịp chuyển của bốn mùa.</p>', "alt")
page("festivals", "Lễ hội truyền thống", "Tìm hiểu Hanami, Tanabata, Gion Matsuri, Obon và ý nghĩa của lễ hội trong đời sống người Nhật.", H, B, [("arts", "Nghệ thuật"), ("travel", "Du lịch")])

# ---------- ARTS ----------
H = hero("hero-arts.jpg", "Không gian trà đạo Nhật Bản yên tĩnh", "THE SPIRIT OF JAPANESE CULTURE", "Tinh thần văn hóa Nhật", "Cái đẹp của sự giản dị.")
arts = [("Trà đạo – Sadō", "tea.jpg", "Nghi thức pha và thưởng thức trà", "<p>Sadō (chanoyu) là nghệ thuật pha và thưởng thức trà Matcha. Mỗi động tác đều chú trọng sự tinh tế và lòng hiếu khách. Tinh thần của trà đạo được tóm lược trong bốn chữ: hòa, kính, thanh, tịch.</p>"),
        ("Origami", "origami.jpg", "Hạc giấy origami", "<p>Origami là nghệ thuật gấp giấy. Hạc giấy là hình gấp nổi tiếng nhất, tượng trưng cho điều ước về sức khỏe và hòa bình.</p>"),
        ("Ikebana", "ikebana.jpg", "Cắm hoa Ikebana", "<p>Ikebana là nghệ thuật cắm hoa, trong đó khoảng trống, đường nét và sự cân bằng quan trọng không kém bông hoa.</p>"),
        ("Thư pháp – Shodō", "shodo.jpg", "Thư pháp Shodō bằng bút lông", "<p>Shodō là nghệ thuật viết chữ bằng bút lông và mực. Mỗi nét chữ thể hiện nhịp thở, sự tập trung và tính cách người viết.</p>")]
for n, (t, i, a, p) in enumerate(arts):
    B = (B if n else "") + sec(t.split(" – ")[0], t, split(i, a, p, n % 2 == 1), "" if n % 2 == 0 else "alt")
B += sec("Văn hóa ứng xử", "Những quy tắc nhỏ, ý nghĩa lớn", lst([("Cúi chào", "thể hiện sự tôn trọng"), ("Đúng giờ", "tôn trọng thời gian người khác"), ("Giữ trật tự", "nói khẽ, xếp hàng, giữ vệ sinh nơi công cộng"), ("Tháo giày", "khi vào nhà, đền chùa hoặc phòng trải chiếu tatami"), ("Tôn trọng người khác", "hạn chế gây phiền hà cho cộng đồng")]))
B += sec("Triết lý thẩm mỹ", "Wabi-sabi", '<p class="lead reveal">Wabi-sabi là cách nhìn trân trọng vẻ đẹp giản dị, không hoàn hảo và sự thay đổi theo thời gian, như chiếc bát gốm có vết nứt hay mặt gỗ sẫm màu theo năm tháng.</p>', "alt")
page("arts", "Nghệ thuật và phong tục", "Trà đạo, Origami, Ikebana, Thư pháp Shodō, văn hóa ứng xử và triết lý Wabi-sabi của Nhật Bản.", H, B, [("clothing", "Trang phục"), ("travel", "Du lịch")])

# ---------- TRAVEL ----------
H = hero("hero-travel.jpg", "Chùa năm tầng và hoa anh đào ở Nhật Bản", "EXPLORE THE BEAUTY OF JAPAN", "Khám phá Nhật Bản", "Từ đỉnh núi thiêng đến những thành phố không ngủ.")
places = [("fuji", "fuji.jpg", "Núi Phú Sĩ", "Giữa hai tỉnh Shizuoka và Yamanashi, đảo Honshu", "Cao 3.776 m, nhìn đẹp nhất từ vùng Ngũ Hồ như Kawaguchiko.", "Biểu tượng tinh thần, được UNESCO ghi danh năm 2013."),
          ("kyoto", "kyoto.jpg", "Kyoto", "Đảo Honshu, vùng Kansai", "Đền Fushimi Inari, Kinkaku-ji, Kiyomizu-dera, khu Gion.", "Cố đô, nơi bảo tồn nhiều di sản truyền thống."),
          ("tokyo", "tokyo.jpg", "Tokyo", "Thủ đô, vùng Kanto", "Chùa Sensō-ji, ngã tư Shibuya, đền Meiji.", "Nơi cổ truyền và công nghệ hiện đại cùng tồn tại."),
          ("osaka", "osaka.jpg", "Osaka", "Vùng Kansai, đảo Honshu", "Lâu đài Osaka, phố Dotonbori, takoyaki và okonomiyaki.", "Nổi tiếng là thành phố của ẩm thực."),
          ("hokkaido", "hokkaido.jpg", "Hokkaido", "Đảo cực bắc", "Sapporo, cánh đồng hoa Furano, lễ hội tuyết Sapporo.", "Thiên nhiên rộng lớn, mùa đông tuyết dày.")]
B = ""
for n, (k, i, t, v, h, g) in enumerate(places):
    B += sec(t, t, split(i, "Cảnh " + t, f'<p id="{k}"><b>Vị trí:</b> {v}.</p><p><b>Điểm nổi bật:</b> {h}</p><p><b>Giá trị:</b> {g}</p>', n % 2 == 1), "alt" if n % 2 else "")
B += sec("Bốn mùa", "Mùa đẹp nhất để khám phá", '<div class="seasons"><div><h3>Xuân</h3><p>Hoa anh đào.</p></div><div><h3>Hè</h3><p>Lễ hội và pháo hoa.</p></div><div><h3>Thu</h3><p>Lá đỏ.</p></div><div><h3>Đông</h3><p>Tuyết và cảnh quan mùa đông.</p></div></div>')
page("travel", "Du lịch Nhật Bản", "Gợi ý các điểm đến: núi Phú Sĩ, Kyoto, Tokyo, Osaka, Hokkaido và mùa đẹp nhất để đi.", H, B, [("about", "Đất nước Nhật Bản"), ("index", "Trang chủ")])

# ---------- README ----------
rows = "\n".join(f"| `{n}` | {a} |" for n, a in sorted(used.items()))
open("README.md", "w", encoding="utf-8").write(f'''# JAPAN CULTURE – Bài thực hành Tin học 12 (2026–2027)

## Chạy website
Mở file `index.html` bằng trình duyệt (cần Internet để tải phông chữ Google Fonts).

## Đưa lên GitHub Pages
1. Tạo repository mới trên github.com, tải toàn bộ thư mục lên (giữ nguyên cấu trúc, `index.html` ở thư mục gốc).
2. Vào **Settings → Pages** → mục **Branch** chọn `main`, thư mục `/ (root)` → **Save**.
3. Sau 1–2 phút, trang có địa chỉ dạng `https://tên-tài-khoản.github.io/tên-repo/`.

## Nhúng vào Google Sites
Trong Google Sites: **Chèn → Nhúng → Theo URL** → dán địa chỉ GitHub Pages ở trên → **Chèn**.

## Thay ảnh
Đặt ảnh vào `assets/images/` đúng tên trong bảng dưới (jpg, ngang, khoảng 1600 px). Khi chưa có ảnh, website hiển thị khung ghi chú “Cần thay ảnh”.
Nên dùng ảnh từ Unsplash, Pexels, Wikimedia Commons và ghi nguồn.

| Tên file | Nội dung cần |
|---|---|
{rows}

## Đổi tên người thực hiện
Mở `build.py`, sửa `[Họ và tên]`, `[Lớp]` trong hàm `page()`, rồi chạy `python build.py`. Hoặc sửa trực tiếp ở chân trang của 7 file HTML.
''')
