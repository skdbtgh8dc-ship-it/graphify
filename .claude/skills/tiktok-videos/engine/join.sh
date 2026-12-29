e=$1; printf "file '%s'\n" $PWD/seg/${e}_0.mp4 $PWD/seg/${e}_1.mp4 > seg/$e.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/$e.txt -i projekte/$e/assets/ton.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart -shortest fertig/$2.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=duration,size -of csv=p=0 fertig/$2.mp4
