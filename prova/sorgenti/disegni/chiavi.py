from playwright.sync_api import sync_playwright;from PIL import Image;import io
O,O2,B,B2,R,R2='#e0a526','#c98a1c','#dd9a35','#bd7a2a','#d2553a','#ad3f29'
def key(x,y,a,L,c,s):  # testa tonda col buco in (0,0), gambo in giu' lungo L, due denti
    b=f'M-13 40V{L}L0 {L+15}L13 {L}V{L-8}H34V{L-34}H20V{L-48}H34V{L-74}H13V40Z'
    return f'<g transform="translate({x} {y}) rotate({a})"><path fill="{c}" d="{b}"/><path fill="{s}" d="M-13 60V{L}L0 {L+15}V60Z"/><path fill="{c}" fill-rule="evenodd" d="M0-64A64 64 0 1 1-.1-64ZM0-46A22 22 0 1 0 .1-46Z"/><path fill="{s}" d="M-64 0A64 64 0 0 0 0 64V48A48 48 0 0 1-48 0Z"/></g>'
S=f'''<svg xmlns="http://www.w3.org/2000/svg" width="471" height="708" viewBox="0 0 471 708"><path d="M185 330A117 150 0 1 1 186 330" fill="none" stroke="{O}" stroke-width="31"/>
{key(268,352,-52,196,B,B2)}
<g transform="translate(192 330) rotate(-16)"><path d="M-9 0H9V80H-9Z" fill="{O2}"/><rect x="-31" y="66" width="62" height="220" rx="16" fill="{R}"/><path d="M-31 82A16 16 0 0 1-15 66H-7V286H-15A16 16 0 0 1-31 270Z" fill="{R2}"/><rect x="-4" y="92" width="22" height="22" rx="11" fill="#f7f1dc"/></g>
{key(108,378,6,250,O,O2)}
<path d="M112 296A117 150 0 0 0 236 315" fill="none" stroke="{O}" stroke-width="31"/></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':471,'height':708});g.set_content('<style>body{margin:0}</style>'+S);d=g.screenshot(omit_background=True);b.close()
Image.open(io.BytesIO(d)).save('/home/claude/sz/imp/z/x3/i_chiavi.webp',quality=94,method=6)
