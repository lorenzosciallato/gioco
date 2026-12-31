// IL CALCIO IN CULO — solo dati (scritto da imp/z/cal.py; non toccare a mano)
// i_cal_a/b/c/d: il mister messicano di profilo verso destra, tutte nello STESSO riquadro w x h e alla stessa scala, col piede d'appoggio nello stesso punto.
// Per ogni posa, in frazioni del riquadro: piede = piede d'appoggio (in c e' la punta, e' sulle punte), punta = punta della scarpa che calcia
// (in d: punta della scarpa davanti), anca = perno dell'anca (stimato a occhio).
// i_cal_0 = posa a senza la gamba che calcia, stesso riquadro; i_cal_g = la gamba (piegata, com'e' in a), perno (pu,pv) da appendere su a.anca, SOPRA il corpo:
// angolo 0 = posa a, orario (+) la alza dietro, antiorario (-) la porta giu' e avanti. Regge bene tra -0.6 e +0.6.
// casa = sfondo ib_casamx.webp: soglia = bordi sinistro e destro della porta, terra = linea di terra, in frazioni.
const ZCAL={"w":900,"h":896,"a":{"n":"cal_a","piede":[0.488,0.9971],"punta":[0.0026,0.3645],"anca":[0.3807,0.5336]},"b":{"n":"cal_b","piede":[0.488,0.9971],"punta":[0.9973,0.3945],"anca":[0.4987,0.5693]},"c":{"n":"cal_c","piede":[0.488,0.9971],"punta":[0.7482,0.0023],"anca":[0.6184,0.5215]},"d":{"n":"cal_d","piede":[0.488,0.9971],"punta":[0.646,0.961],"anca":[0.5154,0.6393]},"0":{"n":"cal_0"},"g":{"n":"cal_g","w":395,"h":305,"pu":0.8607,"pv":0.7268},"casa":{"n":"b_casamx","w":1080,"h":1350,"soglia":[0.206,0.419],"terra":0.8}};
