# JAPAN CULTURE – Bài thực hành Tin học 12 (2026–2027)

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
| `crane.jpg` | Chim hạc Nhật Bản |
| `festival.jpg` | Lễ hội truyền thống Nhật Bản |
| `fuji.jpg` | Cảnh Núi Phú Sĩ |
| `fuji2.jpg` | Núi Phú Sĩ phủ tuyết |
| `gion.jpg` | Đoàn xe kiệu của lễ hội Gion Matsuri ở Kyoto |
| `hanami.jpg` | Người dân ngắm hoa anh đào |
| `hero-about.jpg` | Núi Phú Sĩ phía sau hồ nước phẳng lặng |
| `hero-arts.jpg` | Không gian trà đạo Nhật Bản yên tĩnh |
| `hero-clothing.jpg` | Người phụ nữ mặc Kimono giữa khung cảnh Nhật Bản |
| `hero-cuisine.jpg` | Bàn ăn Nhật Bản với nhiều món truyền thống |
| `hero-festivals.jpg` | Lễ hội truyền thống với lồng đèn Nhật Bản |
| `hero-home.jpg` | Núi Phú Sĩ, hồ Kawaguchiko và hoa anh đào mùa xuân |
| `hero-travel.jpg` | Chùa năm tầng và hoa anh đào ở Nhật Bản |
| `hokkaido.jpg` | Cảnh Hokkaido |
| `ikebana.jpg` | Cắm hoa Ikebana |
| `kimono-portrait.jpg` | Chân dung phụ nữ mặc Kimono |
| `kimono.jpg` | Phụ nữ mặc Kimono truyền thống |
| `kyoto.jpg` | Cảnh Kyoto |
| `map.jpg` | Bản đồ Nhật Bản với bốn đảo chính |
| `matcha.jpg` | Một tách Matcha và dụng cụ trà đạo |
| `obon.jpg` | Lồng đèn và điệu múa Bon Odori |
| `origami.jpg` | Hạc giấy origami |
| `osaka.jpg` | Cảnh Osaka |
| `ramen.jpg` | Món Ramen |
| `sakura.jpg` | Hoa anh đào nở rộ |
| `sashimi.jpg` | Món Sashimi |
| `shodo.jpg` | Thư pháp Shodō bằng bút lông |
| `sushi-ramen.jpg` | Sushi và Ramen Nhật Bản |
| `sushi.jpg` | Món Sushi |
| `tanabata.jpg` | Cành tre treo giấy điều ước Tanzaku |
| `tea-origami.jpg` | Trà đạo và Origami |
| `tea.jpg` | Nghi thức pha và thưởng thức trà |
| `tempura.jpg` | Món Tempura |
| `tokyo.jpg` | Cảnh Tokyo |
| `torii.jpg` | Cổng torii đỏ |
| `wagashi.jpg` | Món Wagashi |
| `yukata.jpg` | Yukata trong lễ hội mùa hè |

## Đổi tên người thực hiện
Mở `build.py`, sửa `[Họ và tên]`, `[Lớp]` trong hàm `page()`, rồi chạy `python build.py`. Hoặc sửa trực tiếp ở chân trang của 7 file HTML.
