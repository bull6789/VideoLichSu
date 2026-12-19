#!/bin/bash
# Buoc 3 (sau khi da viet plan.py va kiem tra sheet): dung du 5 file va chep vao <tap>/video/
# Dung: bash dung.sh <thu_muc_tap_trong_kho> <thu_muc_lam_viec> <TenTap>
set -e
SRC=$(realpath "$1"); W=$(realpath "$2"); N="$3"; T=$(dirname "$(realpath "$0")")
export HSLS_FONT="$T/font/Montserrat.ttf"; E="$T/imgpack.py"
cd "$W"
# ngat nghi + hieu ung am thanh (giu ban goc trong sents_goc.json / audio_goc.mp3)
python3 "$T/ngat_nghi.py" "$W"
python3 "$T/tron_am.py" "$W"
python3 $E "$W" part 0/2 > l0.txt 2>&1 &
python3 $E "$W" part 1/2 > l1.txt 2>&1 &
wait
printf "file 'part0.mp4'\nfile 'part1.mp4'\n" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy v.mp4
AT=$(python3 -c "import json;print(json.load(open('sents.json'))['T'])")
ffmpeg -y -loglevel error -i audio.mp3 -af "apad=pad_dur=2.6,afade=t=out:st=$(python3 -c "print($AT-0.5)"):d=3" -c:a aac -b:a 128k a.m4a
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
VB=$(python3 -c "d=$D; print(min(2500, int(88e6*8/d/1000 - 128 - 20)))")
ffmpeg -y -loglevel error -i v.mp4 -c:v libx264 -preset medium -b:v ${VB}k -pass 1 -passlogfile p2 -r 30 -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i v.mp4 -i a.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -b:v ${VB}k -maxrate $((VB*2))k -bufsize $((VB*3))k -pass 2 -passlogfile p2 -r 30 -pix_fmt yuv420p -c:a copy -shortest -movflags +faststart FULL.mp4
python3 $E "$W" vert 1,9 > lv.txt 2>&1
NAME=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('p','$W/plan.py');m=u.module_from_spec(s);s.loader.exec_module(m);print(m.NAME)")
mkdir -p "$SRC/video"
cp FULL.mp4 "$SRC/video/$N.mp4"
cp "${NAME}_doc_1.mp4" "$SRC/video/${N}_Shorts_1.mp4"
cp "${NAME}_TikTok_Doc.mp4" "$SRC/video/${N}_TikTok_Doc.mp4"
cp plan.py "$SRC/plan.py"
ls -la "$SRC/video"
for f in "$SRC"/video/*.mp4; do echo "$f $(stat -c%s "$f")"; done
