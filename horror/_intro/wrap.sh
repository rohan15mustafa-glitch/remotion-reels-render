#!/bin/bash
# jhalak (data.json "hook" sec) -> chhota intro 5s -> disclaimer 5s -> kahani -> poora intro 10s
# bash wrap.sh <list.txt> <kahani ki aawaz> <data.json>  => list.txt badalta hai, full.flac banata hai. hook na ho to intro sab se pehle.
set -e
L="$1"; A="$2"; J="$3"; Z="$(cd "$(dirname "$0")" && pwd)"; PY=$(command -v python3 || command -v python)
"$PY" -c "" 2>/dev/null || PY=python
X="-an -c:v libx264 -threads 1 -preset fast -crf 22 -pix_fmt yuv420p -r 24"
frames() { ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$1" | tr -d '\r,'; }
for k in intro_short disclaimer intro; do ffmpeg -nostdin -v error -y -i "$Z/$k.mp4" $X w_$k.mp4; done
HF=$("$PY" -c "import json,sys;print(round(float(json.load(open(sys.argv[1],encoding='utf-8')).get('hook',0))*24))" "$J" | tr -d '\r')
S=0; : > w_a.txt; : > w_b.txt; n=0
while read -r line; do
  f="${line#file \'}"; f="${f%\'}"; c=$(frames "$f"); e=$((S + c))
  if [ $e -le $HF ]; then echo "$line" >> w_a.txt
  elif [ $S -ge $HF ]; then echo "$line" >> w_b.txt
  else   # jhalak isi hisse ke beech khatam hoti hai
    q=$((HF - S))
    ffmpeg -nostdin -v error -y -i "$f" -vf "trim=end_frame=$q,setpts=PTS-STARTPTS" $X w_h1.mp4
    ffmpeg -nostdin -v error -y -i "$f" -vf "trim=start_frame=$q,setpts=PTS-STARTPTS" $X w_h2.mp4
    echo "file 'w_h1.mp4'" >> w_a.txt; echo "file 'w_h2.mp4'" >> w_b.txt
  fi
  S=$e
done < "$L"
sec() { awk "BEGIN{printf \"%.6f\", $1/24}"; }
I=$(sec $(frames w_intro_short.mp4)); D=$(sec $(frames w_disclaimer.mp4)); O=$(sec $(frames w_intro.mp4)); H=$(sec $HF); T=$(sec $S)
N="aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo,apad"
if [ "$HF" -gt 0 ]; then
  G="[2:a]$N,asplit=2[x][y];[x]atrim=0:$H,afade=out:st=$(awk "BEGIN{print $H-0.06}"):d=0.06[h];[y]atrim=$H:$T,asetpts=PTS-STARTPTS,afade=in:st=0:d=0.03[c]"; P="[h][a][b][c][d]concat=n=5"
else G="[2:a]$N,atrim=0:$T[c]"; P="[a][b][c][d]concat=n=4"; fi
ffmpeg -nostdin -v error -y -i "$Z/intro_short.mp4" -i "$Z/disclaimer.mp4" -i "$A" -i "$Z/intro.mp4" -filter_complex "[0:a]$N,atrim=0:$I[a];[1:a]$N,atrim=0:$D[b];[3:a]$N,atrim=0:$O[d];$G;$P:v=0:a=1" full.flac
(cat w_a.txt; echo "file 'w_intro_short.mp4'"; echo "file 'w_disclaimer.mp4'"; cat w_b.txt; echo "file 'w_intro.mp4'") > "$L"
echo "wrap: jhalak $H + intro $I + disclaimer $D + baqi kahani + aakhri intro $O (kahani kul $T)"
