#!/bin/bash
# Reconstruye Oculopedia y publica dist en la rama main (la que despliega Hostinger en public_html).
# Uso: tools/publicar-ocu.sh "Mensaje del commit"
set -e
P=/home/user/oculopedia; W=/home/user/ocu-web; R=https://github.com/sosarme-hue/oculopedia.git
cd $P
cp tools/remoto.json _img/lista.json
GX_REMOTO=1 python3 build.py > /tmp/build-ocu.log 2>&1 || { tail -5 /tmp/build-ocu.log; exit 1; }
tail -1 /tmp/build-ocu.log
for d in index.html en/index.html blog en/blog congresos _img .htaccess sitemap.xml; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done
# Los exámenes solo se exigen si hay banco de preguntas (tools/exam/out/lote1)
if ls tools/exam/out/lote1/q*.txt >/dev/null 2>&1; then for d in examenes en/exams; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done; fi
if [ ! -d $W/.git ]; then
  if git ls-remote --exit-code $R main >/dev/null 2>&1; then git clone -q -b main $R $W
  else mkdir -p $W && cd $W && git init -q -b main && git remote add origin $R; fi
fi
cd $W
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a $P/dist/. .
git add -A
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "${1:-Oculopedia: web generada}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MaQ7SgnNcEwznZQTwJnaKv" || echo "sin cambios"
git push -q -u origin main && echo "main publicada"
