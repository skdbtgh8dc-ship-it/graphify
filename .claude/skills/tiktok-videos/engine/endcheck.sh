F=$1; O=$2; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 $F
ffprobe -v error $F >/dev/null 2>&1 || { echo NOCH NICHT FERTIG; exit 1; }
ffmpeg -hide_banner -nostats -i $F -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E 'I:|Peak:'
rm -rf ec_$O; mkdir ec_$O; seq 0 39 | xargs -P3 -I{} sh -c "ffmpeg -v error -y -ss \$(python3 -c \"print(({}+.5)*$D/40)\") -i $F -frames:v 1 -vf scale=200:-1 ec_$O/\$(printf %02d {}).png"
ffmpeg -v error -y -i ec_$O/%02d.png -vf tile=10x4 -frames:v 1 $O.jpg
