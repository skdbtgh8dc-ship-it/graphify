E=$1; n=$(python3 -c "import json;print(json.load(open('out/$E.json'))['frames'])"); k=4; rm -f seg/$E*
for i in 0 1 2 3; do RW=${RW:-720} JS=js/${E}_b.js node render2.js $E $((n*i/k)) $((n*(i+1)/k)) seg/${E}_$i.mp4 > seg/${E}_$i.log 2>&1 & done; wait
for i in 0 1 2 3; do echo "file '$PWD/seg/${E}_$i.mp4'"; done > seg/$E.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/$E.txt -i projekte/$E/assets/ton.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart -shortest fertig/$2.mp4
