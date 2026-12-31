# bogen.sh <name> f1,f2,... : Kontaktbogen, 4 parallel
rm -f b_*; IFS=, read -ra F <<< "$2"; for k in 0 1 2 3; do L=""; for ((i=k;i<${#F[@]};i+=4)); do L="$L,${F[i]}"; done; [ -n "$L" ] && RW=432 node bild.js js/nacht_b.js out/nacht.json b "${L:1}" & done; wait
ffmpeg -v error -y -pattern_type glob -i 'b_*.jpg' -vf "scale=${3:-270}:-2,tile=${4:-7}x${5:-3}" -frames:v 1 $1.jpg
