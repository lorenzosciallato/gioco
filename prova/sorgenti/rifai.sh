cd /home/claude/sz && python3 monta.py && node sin.js && python3 - <<'P'
t=open('pub/index.html',encoding='utf8').read();k='requestAnimationFrame(loop);\n})();'
i=t.rindex(k);t=t[:i]+'window.__ev=c=>eval(c);'+t[i:];open('pub/dbg.html','w',encoding='utf8').write(t)
P
./salva.sh
curl -s -o /dev/null localhost:8134/dbg.html || (cd pub; setsid nohup python3 -m http.server 8134 >/dev/null 2>&1 &)
