# Abschnitte in Reihenfolge des fertigen Films, in kleine Stücke geteilt, 4 gleichzeitig
python3 - <<'P'
S=[(0,702),(2100,2178),(2358,2460),(2178,2358),(2580,2940),(2460,2580),(702,1980)];n=0;j=[]
for a,b in S:
    k=max(1,round((b-a)/90))
    for i in range(k):j.append((n,a+(b-a)*i//k,a+(b-a)*(i+1)//k));n+=1
open('teil/jobs','w').write(''.join(f'{n:03d} {a} {b}\n' for n,a,b in j))
for x in'mo':open(f'teil/{x}.txt','w').write(''.join(f'file {x}{n:03d}.mp4\n' for n,_,_ in j))
P
xargs -P4 -L1 sh -c 'node render2x.js $1 $2 teil/m$0.mp4 teil/o$0.mp4 > teil/l$0.log 2>&1 && echo $0 >> teil/ok' < teil/jobs
f(){ ffmpeg -v error -y -f concat -i teil/$1.txt -i ton2.wav -map 0:v -map 1:a -af "loudnorm=I=-15:TP=-1.5" -ar 48000 -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -threads 2 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$2"; }
f m Schulhof-Feuerschlacht-mit-Untertitel.mp4 & f o Schulhof-Feuerschlacht-ohne-Untertitel.mp4 & wait
echo Fehler $(cat teil/l*.log | grep -c ERR); wc -l < teil/jobs; wc -l < teil/ok
for v in Schulhof-*.mp4; do ls -la $v; ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration,width,height -of csv=p=0 $v; done
ffmpeg -v error -y -i Schulhof-Feuerschlacht-mit-Untertitel.mp4 -vf "fps=0.43,scale=216:-2,tile=10x4" -frames:v 1 end.jpg; echo ALLES
