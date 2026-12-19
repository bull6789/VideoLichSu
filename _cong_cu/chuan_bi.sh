#!/bin/bash
# Buoc 1: chep anh + am thanh cua 1 tap vao thu muc lam viec, can thoi gian ban doc.
# Dung: bash chuan_bi.sh <thu_muc_tap_trong_kho> <thu_muc_lam_viec>
set -e
SRC=$(realpath "$1"); W="$2"; T=$(dirname "$(realpath "$0")")
mkdir -p "$W/img"
cp "$SRC"/anh/*.jpg "$SRC"/anh/*.png "$W/img/" 2>/dev/null || true
python3 "$T/tach_ghi_chu.py" "$SRC/01_BAN_DOC.txt" "$W/script.txt" "$W/ghi_chu.json"
cp "$(ls "$SRC"/*.mp3 | head -1)" "$W/audio.mp3"
python3 "$T/align_v.py" "$W/script.txt" "$W/audio.mp3" "$W/sents.json"
python3 - "$W" <<'PY'
import json,sys; d=json.load(open(sys.argv[1]+'/sents.json'))
print('T', d['T'])
for i,s in enumerate(d['sents']): print(i, s['p'], round(s['start'],1), s['text'][:80])
PY
python3 - "$W" <<'PY'
from PIL import Image, ImageDraw; import glob,sys
fs=sorted(glob.glob(sys.argv[1]+'/img/*'))
for k in range(0,len(fs),16):
    S=Image.new('RGB',(4*480,4*270))
    for i,f in enumerate(fs[k:k+16]):
        im=Image.open(f).convert('RGB').resize((480,270)); d=ImageDraw.Draw(im); d.text((6,6),f.split('/')[-1],fill=(255,255,0))
        for g in (1,2,3): d.line([(g*120,0),(g*120,270)],fill=(255,255,255)); d.line([(0,g*67),(480,g*67)],fill=(255,255,255))
        S.paste(im,((i%4)*480,(i//4)*270))
    S.save(f'{sys.argv[1]}/anh_tong_{k//16}.jpg',quality=80); print('xem', f'{sys.argv[1]}/anh_tong_{k//16}.jpg')
PY
