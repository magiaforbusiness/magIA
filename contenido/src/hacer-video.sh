#!/bin/bash
# Genera un vídeo completo: fotogramas (Playwright) + música original (numpy) + MP4 y portada.
# Uso: ./hacer-video.sh <guion> [carpeta de trabajo]    -> ../videos/<guion>.mp4 y ../videos/<guion>.jpg
set -e
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}
N=$1; W=${2:-/tmp/magia-trabajo}; mkdir -p $W ../videos; python3 build.py >/dev/null
rm -rf $W/$N; node render.js $N $W/$N 0 $(( $(python3 -c "import json;print(json.load(open('scripts/$N.json'))['total'])") - 1 )) 4
python3 musica3.py scripts/$N.json $W/$N.raw.wav >/dev/null
M=$(ffmpeg -hide_banner -y -i $W/$N.raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i $W/$N.raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.891:level=disabled,aresample=48000" -ar 48000 -c:a pcm_s16le $W/$N.wav
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i $W/$N/%04d.png -i $W/$N.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest ../videos/$N.mp4
node render.js $N --cover ../videos/$N.jpg
echo "OK $N $(ffprobe -v error -show_entries format=duration -of csv=p=0 ../videos/$N.mp4) s"
