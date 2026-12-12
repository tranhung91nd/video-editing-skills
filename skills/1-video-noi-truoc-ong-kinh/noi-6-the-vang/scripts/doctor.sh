#!/bin/bash
set -eu
root="$(cd "$(dirname "$0")/.." && pwd)"
py="${TH_PYTHON:-$root/.venv/bin/python}"
for cmd in ffmpeg ffprobe node npm; do
  command -v "$cmd" >/dev/null || { echo "Thiếu $cmd"; exit 1; }
done
"$py" -c "import numpy, mlx_whisper"
cd "$root/assets/remotion"
test -x node_modules/.bin/remotion || { echo "Hãy chạy scripts/setup.sh"; exit 1; }
node -e 'if (require("./node_modules/remotion/package.json").version !== require("./package.json").dependencies.remotion) throw Error("Sai phiên bản Remotion")'
command -v yt-dlp >/dev/null || echo "Cài thêm yt-dlp nếu cần tìm cảnh TikTok."
echo "Mẫu 6 · Thẻ Vàng đã sẵn sàng."
