---
name: talking-head-editor
description: Dựng video người nói trước máy quay (talking-head) dọc 9:16 theo một trong 4 mẫu — Chữ Vàng (chữ động vàng + thẻ đồ hoạ, kiểu video bán khoá học), Nhịp Nhanh (cắt cảnh 1–2 giây, màn chia đôi, thẻ kính, nhạc + tiếng động), Đồ Hoạ Động (đồ hoạ chuyển động viết bằng code xen giữa người nói), Phụ Đề Karaoke (phụ đề đổi màu theo từ + cảnh chèn phủ khung). Tự chép lời bằng Whisper, cắt khoảng lặng, bám chữ theo lời nói, render MP4 bằng Remotion hoặc HyperFrames. Dùng khi người dùng gửi video quay mình nói và muốn edit, thêm chữ, phụ đề, hiệu ứng, cảnh minh hoạ, hoặc nhắc "edit kiểu talking head", "video chuyên gia", "video bán khoá học", tên một trong 4 mẫu. Không dùng cho video du lịch cắt cảnh theo nhạc (đó là reference-video-editor).
---

# Talking-head editor: 4 mẫu

Biến video quay người nói thành video dọc 1080×1920 có chữ, đồ hoạ và cảnh chèn bám sát lời nói. Giao tiếp bằng tiếng Việt.

## Chọn mẫu

| Mẫu | Trông thế nào | Hợp với | Công cụ | Hướng dẫn |
|---|---|---|---|---|
| **Chữ Vàng** | Từ khoá vàng to có quầng sáng, phụ đề gõ chữ, thẻ danh sách/so sánh/bằng chứng toàn màn hình, cảnh chèn nổi phía trên | Video chuyên gia, bán khoá học/dịch vụ, nhiều ý cần tóm | Remotion | mục "Mẫu Chữ Vàng" bên dưới |
| **Nhịp Nhanh** | Cắt cảnh 1–2 giây: chia đôi (cảnh chèn trên, người dưới), cận mặt, thẻ kính mờ; phụ đề 1–3 từ trong hộp tối; nhạc + tiếng động nhẹ | Reel quảng cáo, chia sẻ nhanh cần giữ người xem tới cuối | HyperFrames | [references/nhip-nhanh.md](references/nhip-nhanh.md) |
| **Đồ Hoạ Động** | Ý quan trọng chuyển sang đồ hoạ chuyển động nền navy chữ vàng (vật này biến thành vật kia đúng từ đang nói); phụ đề đổi màu theo từ | Giải thích khái niệm, cơ chế, so sánh; video thương hiệu chỉn chu | HyperFrames + code | [references/do-hoa-dong.md](references/do-hoa-dong.md) |
| **Phụ Đề Karaoke** | Phụ đề trắng đậm, từ đang nói đổi màu; vài cảnh chèn phủ kín khung | Video dài, phỏng vấn, podcast cắt ngắn; cần làm nhanh | Remotion | [references/phu-de-karaoke.md](references/phu-de-karaoke.md) |

Người dùng không nói mẫu nào thì hỏi một câu kèm bảng trên (hoặc dựng thử 10–15 giây đầu ở 2 mẫu hợp nhất cho họ chọn). Ba mẫu sau dựng từ mã nguồn mở MIT, ghi công ở [references/nguon-mau.md](references/nguon-mau.md).

## Cài một lần

```bash
scripts/setup.sh     # Remotion (npm ci), Whisper (.venv), HyperFrames, GSAP; cuối cùng chạy doctor.sh
scripts/doctor.sh    # kiểm tra lại bất cứ lúc nào
```

Đã có sẵn thư viện thì trỏ tới để khỏi tải lại: `TH_NODE_MODULES=<node_modules Remotion 4.0.484> TH_PYTHON=<python có mlx_whisper> scripts/setup.sh`.

## Đầu vào

- **Video gốc** (bắt buộc): người nói nhìn máy quay, tốt nhất quay dọc.
- **Tư liệu chèn** (tuỳ chọn): ảnh, quay màn hình, cảnh minh hoạ, ảnh kết quả khách hàng, nhạc nền.

Chỉ dùng số liệu, tên người và ảnh bằng chứng do người dùng cung cấp hoặc có trong lời nói. Không bịa kết quả, không dựng ảnh giả làm bằng chứng. Thiếu tư liệu thì báo chỗ nên bổ sung.

## Các bước chung

Mỗi job một thư mục:

```
job-<tên>/
  media/raw.mp4        bản làm việc 1080x1920 30 fps
  media/assets/...     tư liệu chèn, nhạc
  analysis/            transcript.txt, words.json, cuts.json (+ words_cut.json, transcript_cut.txt)
  out/                 MP4 và bảng ảnh QC
```

1. **Tạo job và chép lời:** `scripts/new_job.sh <video> job-x`. Ra `transcript.txt`, `words.json` (mốc từng từ), `cuts.json` (đoạn giữ sau khi bỏ khoảng lặng > 0,4 s). Whisper hay nghe sai tên riêng và thuật ngữ: đọc lại, sửa theo ngữ cảnh. Xem vài khung hình để biết vị trí khuôn mặt và chữ/logo có sẵn.
2. **Chốt đoạn giữ:** sửa `cuts.json`, bỏ câu lỡ, lặp, ậm ừ; quay nhiều lần một câu thì giữ lần cuối; không cắt giữa từ.
3. **Dựng theo mẫu đã chọn.** Ba mẫu Nhịp Nhanh, Đồ Hoạ Động, Phụ Đề Karaoke chạy `python3 scripts/cat_cut.py job-x [--fix fix.json]` trước để ra `media/cut.mp4` và lời theo thời gian sau cắt, rồi làm theo file hướng dẫn của mẫu.
4. **Bản nháp 720p trước** (`--draft`, hoặc `--scale=0.6667` với Chữ Vàng); chỉ render 1080p một lần khi người dùng chốt.
5. **Soát trước khi giao:** mở bảng ảnh trong `out/qc-*` và vài khung cỡ thật: chữ không tràn, không đè mặt/miệng, dấu tiếng Việt đủ, chữ khớp câu đang nói, cảnh chèn không méo, không lộ logo/hotline bên khác. Nghi cụt từ ở điểm cắt thì chép lời lại file xuất và so.

Nguyên tắc chung cho mọi mẫu:
- Ảnh và video chèn không che hết người nói lâu; với video bán dịch vụ du lịch ưu tiên cảnh có đông khách (nhất là khách nước ngoài).
- Phụ đề tiếng Việt không được ngắt giữa từ ghép ("rủi | ro"); các script tự gộp theo `scripts/vn_words.py`, chỗ nào sai thì viết `chunks` tay.
- Repo mẫu lạ tải từ GitHub phải quét mã độc trước khi chạy (xem nguon-mau.md).

## Mẫu Chữ Vàng

Phong cách rút từ video mẫu 4:40 của Mai Kim Quý; thông số đo chi tiết ở [references/chu-vang-style.md](references/chu-vang-style.md). Chữ đặt ở khoảng 57–70% chiều cao trên dải tối nhẹ, nên mặt người nói nên nằm ở nửa trên khung. Viết `job-x/sync.json` theo cụm từ được nói rồi `python3 scripts/chu_vang_sync.py job-x` ra `edit.json`, hoặc viết thẳng `edit.json`.

### Viết `edit.json`

Đọc [references/chu-vang-plan.md](references/chu-vang-plan.md) để biết cấu trúc và từng loại phần tử. Mọi mốc thời gian ghi theo **thời gian video gốc** (đúng mốc trong transcript); template tự đổi sang thời gian sau cắt.

Nguyên tắc nội dung, theo video mẫu:

- Chữ **tóm ý**, không chép nguyên lời. Mỗi câu nói một cụm chữ, đổi sau 2–4 giây.
- Ý chính của đoạn dùng `hero`: dòng nhỏ dẫn, 1–4 từ khoá vàng in hoa, dòng nhỏ bổ sung. Câu chuyển tiếp dùng `sub` hai dòng gõ từng ký tự. Xen kẽ hai loại, không để ba `hero` liền nhau.
- Phần lớn `hero` để cỡ thường. Dùng `size: "lg"` cho từ khoá mở phần, và `"xl"` cho một hai từ then chốt của cả video (con số, tên sản phẩm).
- Mỗi phần mới trong bài (thứ nhất, thứ hai…) mở bằng `hero` có `number`.
- Lần đầu nhắc tên sản phẩm, chương trình hoặc dịch vụ thì dùng `brand`.
- Cứ 15–25 giây có một phần tử toàn màn hình (`card`, `compare`, `proof`) hoặc `broll`/`pip` dài 3–8 giây, đặt đúng lúc lời nói liệt kê, so sánh, nêu kết quả hoặc nhắc tới thứ có thể cho xem.
- 3 giây đầu phải có `hero` nêu lời hứa của video. Câu kêu gọi cuối dùng `cta`.
- Không đặt `hero`/`sub` trong lúc thẻ toàn màn hình đang hiện (thẻ che mất).
- Ảnh và video chèn không được che hết người nói: khi phía trên đầu còn khoảng trống thì dùng `pip` với `"pos": "top"` thay cho `broll` phủ kín khung.
- Cảnh minh hoạ cho video bán dịch vụ du lịch: ưu tiên cảnh có đông khách (nhất là khách nước ngoài) hơn cảnh phong cảnh trống, vì tạo cảm giác uy tín.

### Render và kiểm tra

```bash
scripts/chu_vang_render.sh job-x nhap.mp4 --scale=0.6667
```

Bỏ `--scale` và đổi tên thành `final.mp4` khi người dùng chốt bản 1080p (khoảng 1,5 giây máy cho mỗi giây video). Script tự tạo sound effect và xuất bảng ảnh mỗi giây một khung vào `out/qc-<tên>/`. **Phải mở xem các bảng ảnh** và kiểm:

- Chữ không tràn khung, không đè lên mặt, dấu tiếng Việt đủ; từ khoá không bị ép hẹp trông gầy (nếu có thì rút ngắn `main`).
- Phụ đề gõ xong trước khi biến mất.
- Chữ khớp câu đang nói (đối chiếu mốc giây với transcript).
- Thẻ toàn màn hình không che `hero`/`sub`; ảnh chèn không vỡ, không méo.
- Mở từng thẻ ở độ phân giải đầy đủ (không chỉ bảng ảnh thu nhỏ): các dòng chữ, dấu tiếng Việt và đường kẻ không được dính nhau; khoảng cách đều, gọn.
- Điểm cắt không cụt từ: chạy lại `transcribe.py` trên file xuất và so với lời gốc khi nghi ngờ, vì không nghe trực tiếp được.

Sửa `edit.json` rồi render lại tới khi đạt. Báo người dùng đường dẫn file, độ dài, và những chỗ còn thiếu tư liệu.

### Giới hạn của mẫu Chữ Vàng

- Sound effect là tiếng "pop" và "whoosh" tổng hợp; muốn hay hơn thì đặt file riêng vào `media/sfx/pop.wav`, `media/sfx/whoosh.wav`.
- Không tự sinh ảnh minh hoạ. Cần ảnh thì dùng tư liệu người dùng đưa hoặc công cụ tạo ảnh nếu phiên làm việc có.
- Font: Anton (từ khoá, tiêu đề) và Montserrat (chữ còn lại), đúng font của video mẫu, tải từ Google Fonts lúc render nên cần mạng.
- Cỡ chữ, màu, quầng sáng, vị trí và chuyển động đã khớp với mẫu theo số đo trong [references/chu-vang-style.md](references/chu-vang-style.md). Chỉ sửa `assets/remotion/src/index.tsx` khi người dùng muốn khác mẫu; sau khi sửa, render vài khung hình và so lại với mẫu.
- Biến thể chữ nhỏ không quầng sáng ở 30 giây đầu của mẫu chưa được dựng.
