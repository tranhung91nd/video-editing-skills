#!/bin/zsh
# Mẫu CHỮ VÀNG. Dùng: chu_vang_render.sh <job_dir> [tên_file_ra.mp4] [tham số remotion thêm, ví dụ --frames=0-300]
# Đọc <job_dir>/edit.json, media trong <job_dir>/media, xuất <job_dir>/out/<tên>.mp4 và bảng ảnh QC.
set -e
JOB="${1:A}"; NAME="${2:-final.mp4}"; shift; [ $# -gt 0 ] && shift
TPL="${0:A:h:h}/assets/remotion"
[ -e "$TPL/node_modules" ] || { echo "Chưa cài thư viện Remotion: chạy scripts/setup.sh trước."; exit 1; }

SFX="$JOB/media/sfx"
if [ ! -f "$SFX/whoosh.wav" ]; then
  mkdir -p "$SFX"
  ffmpeg -v error -y -f lavfi -i "aevalsrc=0.8*sin(2*PI*(700-2500*t)*t)*exp(-30*t):d=0.12" "$SFX/pop.wav"
  ffmpeg -v error -y -f lavfi -i "anoisesrc=d=0.5:c=pink:a=0.9" \
    -af "highpass=f=500,lowpass=f=6000,afade=t=in:d=0.32,afade=t=out:st=0.32:d=0.18" "$SFX/whoosh.wav"
fi

mkdir -p "$JOB/out"
OUT="$JOB/out/$NAME"
(cd "$TPL" && npx remotion render src/index.tsx Main "$OUT" \
  --props="$JOB/edit.json" --public-dir="$JOB/media" --log=error "$@")

QC="$JOB/out/qc-${NAME:r}"
rm -rf "$QC"; mkdir -p "$QC"
ffmpeg -v error -y -i "$OUT" -vf "fps=1,scale=270:-1,tile=6x3" "$QC/sheet-%02d.jpg"
echo "Xong: $OUT"
echo "Bảng ảnh QC (1 khung/giây): $QC"
