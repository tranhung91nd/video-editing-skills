# Bộ skill dựng video: nói trước ống kính và du lịch

Skill dựng video dọc 9:16 cho Claude/Codex, xếp theo hai nhóm chính. Mỗi mẫu là một skill riêng, cài và gọi riêng được. Ảnh dưới mỗi mẫu lấy từ video đã dựng bằng chính skill đó.

**[Tải toàn bộ, gồm Mẫu 6 (ZIP)](https://github.com/tranhung91nd/video-editing-skills/archive/refs/heads/main.zip)** · [Bản 1.6.0](https://github.com/tranhung91nd/video-editing-skills/releases/download/v1.6.0/video-editing-skills-v1.6.0.zip) · [Tất cả bản tải](https://github.com/tranhung91nd/video-editing-skills/releases)

```text
skills/
  1-video-noi-truoc-ong-kinh/   noi-1-studio-trang-do · noi-2-nhip-nhanh · noi-3-do-hoa-dong · noi-4-phu-de-karaoke · noi-5-hanta · noi-6-the-vang
  2-video-du-lich/              du-lich-1-vang-navy · du-lich-2-nhip-tiktok · du-lich-3-kinh-mo
  3-du-lich-khac/               tour-itinerary-video · tour-ad-vertical · itinerary-overlay-video
```

## 1. Video nói trước ống kính

Gửi video quay mình nói. Skill tự chép lời bằng Whisper, cắt khoảng lặng, rồi thêm chữ, phụ đề, đồ hoạ và cảnh chèn bám theo lời nói.

### Mẫu 1 · Studio Trắng Đỏ — `noi-1-studio-trang-do`
![Mẫu 1 Studio Trắng Đỏ](docs/images/noi-1-studio-trang-do.jpg)
Tách người (giữ cả ghế) đặt lên phông studio sáng, xen cảnh văn phòng thật; từ khoá đỏ hiện từng ký tự, thẻ ảnh, nhãn, checklist và tiếng ting theo lời. Hợp video giới thiệu sự kiện, khoá học hoặc dịch vụ. Dựng bằng HyperFrames; `setup.sh` tải mô hình tách người RVM và tách ghế SAM 2.1 (cần Python 3.10+, tách ghế cần Mac Apple Silicon).

### Mẫu 2 · Nhịp Nhanh — `noi-2-nhip-nhanh`
![Mẫu 2 Nhịp Nhanh](docs/images/noi-2-nhip-nhanh.jpg)
Hợp reel quảng cáo cần giữ người xem tới cuối. Dựng bằng HyperFrames.

### Mẫu 3 · Đồ Hoạ Động — `noi-3-do-hoa-dong`
![Mẫu 3 Đồ Hoạ Động](docs/images/noi-3-do-hoa-dong.jpg)
Hợp giải thích khái niệm, so sánh, video thương hiệu chỉn chu. Dựng bằng HyperFrames.

### Mẫu 4 · Phụ Đề Karaoke — `noi-4-phu-de-karaoke`
![Mẫu 4 Phụ Đề Karaoke](docs/images/noi-4-phu-de-karaoke.jpg)
Nhẹ và nhanh nhất. Hợp video dài, phỏng vấn, podcast cắt ngắn. Dựng bằng Remotion.

### Mẫu 5 · Hanta — `noi-5-hanta`
![Mẫu 5 Hanta](docs/images/noi-5-hanta.jpg)
Dựng đúng bố cục và chuyển động của video Hanta AI. Dựng bằng Remotion.

### Mẫu 6 · Thẻ Vàng — `noi-6-the-vang`
![Mẫu 6 Thẻ Vàng với ô tìm kiếm, cửa sổ minh họa, bảng ưu đãi và thẻ thông tin trong video Topas Ecolodge](docs/images/noi-6-the-vang.jpg)

Giữ giọng người nói, nhấn từ khóa bằng phụ đề trắng vàng và đưa từng thẻ thông tin lên theo lời thoại. Cảnh minh họa có thể phủ toàn màn hình hoặc nằm trong khung bo góc trên nền mờ. Hợp video review, giới thiệu dịch vụ và hướng dẫn. Dựng bằng Remotion.

Mẫu 6 kèm **[10 hiệu ứng âm thanh stereo](skills/1-video-noi-truoc-ong-kinh/noi-6-the-vang/references/style.md#hiệu-ứng-âm-thanh)**. Tiếng gió, nước, ly chạm và âm báo được đặt theo mô tả cảnh và chữ trên màn hình. Có thể chỉnh âm lượng hoặc đặt từng tiếng theo giây. Các hiệu ứng chạy ngoại tuyến.

[Xem hướng dẫn Mẫu 6](skills/1-video-noi-truoc-ong-kinh/noi-6-the-vang/SKILL.md) · [Xem kế hoạch dựng Topas Ecolodge](skills/1-video-noi-truoc-ong-kinh/noi-6-the-vang/references/example.json)

## 2. Video du lịch

Gửi lịch trình hoặc poster tour. Skill viết lời đọc, lồng giọng VieNeu, tìm source TikTok sạch chữ, rồi dựng video dọc khoảng 55 giây: thẻ ngày, bản đồ mini, thanh tiến độ, khung "Tour đã gồm", phụ đề và màn kết giá. Ba mẫu dùng chung một `job.json`, chỉ khác hình thức. Dựng bằng HyperFrames.

### Mẫu 1 · Vàng Navy — `du-lich-1-vang-navy`
![Mẫu 1 Vàng Navy](docs/images/du-lich-1-vang-navy.jpg)

### Mẫu 2 · Nhịp TikTok — `du-lich-2-nhip-tiktok`
![Mẫu 2 Nhịp TikTok](docs/images/du-lich-2-nhip-tiktok.jpg)

### Mẫu 3 · Kính Mờ — `du-lich-3-kinh-mo`
![Mẫu 3 Kính Mờ](docs/images/du-lich-3-kinh-mo.jpg)

## 3. Du lịch khác

| Skill | Dùng khi |
|---|---|
| `tour-itinerary-video` | Video ngang 16:9 giới thiệu tour theo lịch trình (mẫu Cửu Trại Câu V6, Remotion) |
| `tour-ad-vertical` | Quảng cáo tour dọc theo công thức AIDA, giọng VieNeu, thẻ giá, lịch khởi hành (mẫu Nam Ninh 3N2Đ, Remotion) |
| `itinerary-overlay-video` | Đã có video sạch chữ kèm giọng đọc, chỉ cần chèn đồ hoạ lịch trình (mẫu Vietnam 10 ngày, HyperFrames) |

## Cài đặt

Giải nén ZIP, mở Terminal tại thư mục vừa giải nén (nơi có README.md), rồi chạy:

```bash
python3 scripts/validate_package.py
python3 scripts/install.py --target claude
```

Hoặc dùng Git:

```bash
git clone https://github.com/tranhung91nd/video-editing-skills.git
cd video-editing-skills
python3 scripts/install.py --target claude
```

- Chỉ cài một nhóm: `--skill 1-video-noi-truoc-ong-kinh` (hoặc `2-video-du-lich`, `3-du-lich-khac`).
- Chỉ cài một mẫu: `--skill noi-2-nhip-nhanh`.
- Dùng `--target codex` hoặc `--target agents` cho môi trường khác.
- Đã có bản cũ thì thêm `--replace`; script sao lưu trước khi thay.

Sau khi cài, chạy `setup.sh` của từng skill một lần, ví dụ `bash ~/.claude/skills/noi-2-nhip-nhanh/scripts/setup.sh`, rồi `doctor.sh` để kiểm tra. Skill trong nhóm 1 và 2 cần Mac chip Apple (mlx-whisper; nhóm du lịch thêm giọng VieNeu), Node.js 20+ và FFmpeg.

Để cài riêng **Mẫu 6** cho Codex, chạy từ thư mục gốc của repo. Cài thêm `yt-dlp` nếu cần xếp hạng nguồn TikTok theo lượt xem và lượt thích.

```bash
python3 scripts/install.py --target codex --skill noi-6-the-vang
bash ~/.codex/skills/noi-6-the-vang/scripts/setup.sh
```

Gọi skill bằng câu như:

```text
Dùng $noi-2-nhip-nhanh dựng video nói trước máy quay của tôi.
Dùng $noi-6-the-vang dựng Reel 50 giây, giữ giọng thật và trám B-roll theo lời thoại.
Dùng $du-lich-2-nhip-tiktok dựng video tour dọc theo lịch trình này.
```

Cập nhật: `git pull --ff-only` rồi `python3 scripts/install.py --target claude --replace`.

**Bản 1.6.0:** Mẫu 1 Chữ Vàng (`noi-1-chu-vang`) đã gỡ, thay bằng `noi-1-studio-trang-do`. Ai cần mẫu cũ lấy ở bản tải 1.5.0.

**Đổi tên từ bản 1.4.0:** `talking-head-editor` tách thành `noi-1` tới `noi-4`; `talking-head-reference-editor` đổi thành `noi-5-hanta`; `tour-itinerary-daily` tách thành `du-lich-1` tới `du-lich-3`. Bản cài cũ trên máy vẫn chạy, nhưng không được cập nhật nữa.

## Không có trong gói

Video người nói, footage TikTok, nhạc nền, file clone giọng, mô hình TTS/Whisper, khoá API. Các file đó là đầu vào tự cung cấp hoặc do `setup.sh` tải về. Ảnh trong `docs/images/` chỉ để xem trước, không nằm trong skill.

## Kiểm thử kỹ thuật

```bash
python3 -m pip install -r tests/requirements.txt
python3 tests/make_fixtures.py /tmp/video-skills-test
python3 skills/1-video-noi-truoc-ong-kinh/noi-5-hanta/scripts/render.py /tmp/video-skills-test/hanta-smoke --setup-only
python3 skills/1-video-noi-truoc-ong-kinh/noi-5-hanta/scripts/render.py /tmp/video-skills-test/hanta-smoke test.mp4
python3 skills/3-du-lich-khac/tour-itinerary-video/scripts/render.py /tmp/video-skills-test/tour-smoke test.mp4
python3 tests/test_validation.py /tmp/video-skills-test
```

Các fixture chỉ là màu, pattern và tone tổng hợp. Sau kiểm kỹ thuật vẫn cần kiểm nội dung, vị trí người, chữ và âm thanh của từng job thực tế. Đã kiểm trên macOS Apple Silicon; chưa thử Windows/Linux. Mỗi nơi sử dụng tự xác minh quyền tư liệu và điều kiện giấy phép Remotion. Xem [thành phần bên thứ ba](docs/THIRD_PARTY.md) và [kiểm toán](docs/AUDIT.md).
