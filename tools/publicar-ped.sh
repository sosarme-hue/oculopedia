#!/bin/bash
# Reconstruye Pediatripedia y publica dist en la rama main (la que despliega Hostinger en public_html).
set -e
P=/home/user/pediatripedia; W=/home/user/ped-web
cd $P
cp tools/remoto.json _img/lista.json
GX_REMOTO=1 python3 build.py > /tmp/build-ped.log 2>&1 || { tail -5 /tmp/build-ped.log; exit 1; }
tail -1 /tmp/build-ped.log
for d in examenes en/exams blog _img .htaccess; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done
if [ ! -d $W/.git ]; then
  if git ls-remote --exit-code origin main >/dev/null 2>&1; then git clone -q -b main https://github.com/sosarme-hue/PEDIATRIPEDIA.git $W
  else mkdir -p $W && cd $W && git init -q -b main && git remote add origin https://github.com/sosarme-hue/PEDIATRIPEDIA.git; fi
fi
cd $W
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a $P/dist/. .
git add -A
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Pediatripedia: web generada}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MaQ7Sh4qYbjPVWY6zffGrW" || echo "sin cambios"
git push -q -u origin main && echo "main publicada"
