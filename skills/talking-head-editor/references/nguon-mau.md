# Nguồn gốc các mẫu

| Mẫu | Dựa trên | Giấy phép | Phần lấy về |
|---|---|---|---|
| Chữ Vàng | Tự dựng, đo theo video mẫu bán khoá học | — | toàn bộ `assets/remotion/src/index.tsx` (composition `Main`) |
| Nhịp Nhanh | Herk Edit Kit, Nate Herk | MIT | CSS thẻ kính, hộp phụ đề, nhịp cảnh và quy tắc EDITING-PLAYBOOK; viết lại thành `scripts/nhip_nhanh.py` + `assets/nhip-nhanh/style.css` |
| Đồ Hoạ Động | talking-head-editor, Griffin Wooldridge | MIT | `motion-kit.js`, `cine.js`, `cine.css`, grain, chuẩn chuyển động; đổi font và màu sang Playfair/Montserrat navy-vàng, ví dụ run viết lại cho khung dọc |
| Phụ Đề Karaoke | remotion-template, Bootoshi (Video Alchemy) | MIT | cách chia trang phụ đề và tô từ đang nói; viết lại thành `assets/remotion/src/phu-de-karaoke.tsx` |

Font: Montserrat, Playfair Display, Geist Mono theo giấy phép SIL OFL 1.1; bản giấy phép nằm cạnh file font trong `assets/fonts/` và `assets/do-hoa-dong/fonts/`. Giấy phép MIT: Griffin ở `assets/do-hoa-dong/LICENSE-griffin-talking-head-editor.txt`, Herk Edit Kit ở `assets/nhip-nhanh/LICENSE-herk-edit-kit.txt`, Video Alchemy ở `assets/remotion/LICENSE-video-alchemy.txt`.

## Quét mã độc trước khi chạy repo lạ

Khi thử các repo mẫu trên GitHub đã gặp một repo caption Remotion chứa mã độc giấu sau hàng trăm dấu cách ở cuối dòng trong `index.ts`: nó đọc một giao dịch Ethereum qua API công khai rồi chạy nội dung bằng `new Function` + `createRequire`. Trước khi `npm install` hay render repo nào mới tải về:

```bash
grep -rnE "new Function|createRequire|eval\(|child_process|ethplorer|publicnode|atob\(" --include=*.{js,ts,tsx,mjs,cjs} . | grep -v node_modules
awk 'length > 400 {print FILENAME": "FNR}' $(git ls-files '*.ts' '*.tsx' '*.js')
```

Có kết quả lạ thì xoá repo, không chạy.
