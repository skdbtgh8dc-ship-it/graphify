# bash los.sh <ordner> <json> <Name>: rechnet eine Folge in 4 Strängen und fügt sie zusammen
cd "$(dirname "$0")/$1"; rm -rf teil; mkdir teil; python3 - $2 <<'P'
import json,sys
F=round(json.load(open('out/'+sys.argv[1]))['dur']*30);k=round(F/90);J=[(i,F*i//k,F*(i+1)//k) for i in range(k)]
open('teil/jobs','w').write(''.join(f'{n:03d} {a} {b}\n' for n,a,b in J));print('Bilder',F)
for x in'mo':open(f'teil/{x}.txt','w').write(''.join(f'file {x}{n:03d}.mp4\n' for n,_,_ in J))
P
xargs -P4 -L1 sh -c 'node render2x.js $1 $2 teil/m$0.mp4 teil/o$0.mp4 > teil/l$0.log 2>&1 && echo $0 >> teil/ok' < teil/jobs
ffmpeg -v error -y -f concat -i teil/m.txt -i ton2.wav -map 0:v -map 1:a -af "loudnorm=I=-14:TP=-1.5" -ar 48000 -c:v libx264 -preset medium -crf 18 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart $3.mp4
echo Fehler $(cat teil/l*.log | grep -c ERR); ls -la $3.mp4; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration,width,height -of csv=p=0 $3.mp4
ffmpeg -v error -y -i $3.mp4 -vf "fps=0.68,scale=216:-2,tile=10x4" -frames:v 1 end.jpg; echo ALLES
