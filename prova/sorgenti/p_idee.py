r("let ZPG=1;const ZPGN=['Statistiche','Campo','Contratto'];",open('sor/idee.js',encoding='utf8').read()+"let ZPG=1;const ZPGN=['Statistiche','Campo','Contratto','Idee'];")
fz('zSwInit',('Math.min(2,Math.round(x))','Math.min(P.length-1,Math.round(x))',1),("i<2?ZPGN[i+1]:''","i<P.length-1?ZPGN[i+1]:''",1),("i<2?'':'hidden'","i<P.length-1?'':'hidden'",1))
fz('zSwInit',("w.style.scrollBehavior='auto';","zIdeOn();w.style.scrollBehavior='auto';",1))
fz('carHome',("+zPgCt(C)+'</section></div>'","+zPgCt(C)+'</section><section class=\"hxpg\">'+zPgIdee()+'</section></div>'",1),("<span><i></i><i></i><i></i></span>","<span><i></i><i></i><i></i><i></i></span>",1))
i_=b.index('#ui .hxnv{flex:none');b=b[:i_]+open('sor/idee.css',encoding='utf8').read()+b[i_:]
