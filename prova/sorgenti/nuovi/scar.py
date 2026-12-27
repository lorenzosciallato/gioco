import re,subprocess,sys,glob
s=open(glob.glob('/root/.claude/projects/-home-claude/*.jsonl')[0]).read()
for a in sys.argv[1:]:   # pagina=lettera
    p,k=a.split('=');u=re.findall(r'https://export-download\.canva\.com/jfLV8/DAHe74jfLV8/-1/0/%04d-[^"\\ ]+'%int(p),s)[-1];print(k,subprocess.run(['curl','-sS','-o',f'nuovi/tav/{k}.png','-w','%{http_code}',u],capture_output=True,text=True).stdout)
