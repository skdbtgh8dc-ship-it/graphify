n=$(python3 -c "import json;print(json.load(open('out/schule.json'))['frames'])"); k=4; rm -f seg/schule*
for i in 0 1 2 3; do JS=js/schule_b.js node render2.js schule $((n*i/k)) $((n*(i+1)/k)) seg/schule_$i.mp4 > seg/schule_$i.log 2>&1 & done; wait
for i in 0 1 2 3; do echo "file '$PWD/seg/schule_$i.mp4'"; done > seg/schule.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/schule.txt -i projekte/schule/assets/ton.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart -shortest fertig/5_Mein-Lehrer-nennt-mich-Ali_Teil-1.mp4
