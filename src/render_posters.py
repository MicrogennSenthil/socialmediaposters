import re, json, os, sys
from playwright.sync_api import sync_playwright
SRC="/home/claude/poster-canvas/project"
names=["Main","MWhatsapp","MChannel","AIAgent","MPOS","MBar","MStock","MMahal","MAIRevenue","PowerHub"]
def props(n):
    s=open(f"{SRC}/{n}.dc.html").read()
    tag=re.search(r'<dc-import[^>]*>',s).group(0)
    return dict(re.findall(r'([a-z0-9-]+)="([^"]*)"',tag))
def poster(p):
    a=p['accent']
    rows="".join(f'<div class="row"><div class="rl">{p["r"+str(i)]}</div><div class="pill" style="background:{a}">{p["v"+str(i)]}</div></div>' for i in (1,2,3))
    return f'''<div class="poster" style="--a:{a}"><div class="ring" style="border-color:{a}"></div>
<div class="top"><div><div class="brand">MICROGENN</div><div class="since">Hotel software since 2002</div></div>
<svg width="120" height="96" viewBox="0 0 120 96"><rect x="20" y="20" width="80" height="72" rx="4" fill="none" stroke="#fff" stroke-width="4"/><rect x="40" y="4" width="40" height="16" rx="3" fill="none" stroke="#fff" stroke-width="4"/><rect x="32" y="36" width="12" height="12" fill="#fff"/><rect x="54" y="36" width="12" height="12" fill="#fff"/><rect x="76" y="36" width="12" height="12" fill="#fff"/><rect x="32" y="58" width="12" height="12" fill="#fff"/><rect x="76" y="58" width="12" height="12" fill="#fff"/><rect x="52" y="64" width="16" height="28" fill="{a}"/></svg></div>
<div class="tag" style="background:{a}">{p["product"]}</div><h1>{p["headline"]}</h1><p>{p["tagline"]}</p>
<div class="panel"><div class="dots"><i style="background:#0B1F3A"></i><i style="background:#5B6B85"></i><i style="background:{a}"></i><b>{p["panel-title"]}</b></div>{rows}</div>
<div class="cta" style="background:{a}"><div class="c1">WhatsApp us for a FREE demo</div><div class="c2">8825792662 | 9952511119</div><div class="c3">microgenn.com</div></div></div>'''
CSS='''body{margin:0;font-family:Inter,sans-serif}
.poster{width:1080px;height:1350px;box-sizing:border-box;background:#0B1F3A;color:#fff;padding:72px;display:flex;flex-direction:column;gap:34px;position:relative;overflow:hidden}
.ring{position:absolute;right:-180px;top:-180px;width:520px;height:520px;border-radius:50%;border:60px solid;opacity:.18}
.top{display:flex;justify-content:space-between;align-items:center;position:relative}
.brand{font-weight:800;font-size:34px;letter-spacing:4px}.since{font-size:22px;color:#C9D6EA}
.tag{display:inline-flex;align-self:flex-start;color:#0B1F3A;font-weight:600;font-size:28px;padding:10px 24px;border-radius:999px;position:relative}
h1{margin:0;font-weight:800;font-size:72px;line-height:1.04;position:relative}
p{margin:0;font-size:34px;line-height:1.35;color:#C9D6EA;position:relative}
.panel{background:#F4F7FB;color:#0B1F3A;border-radius:28px;padding:28px 32px;display:flex;flex-direction:column;gap:16px;position:relative}
.dots{display:flex;align-items:center;gap:10px}.dots i{width:14px;height:14px;border-radius:50%;display:block}.dots b{margin-left:12px;font-weight:800;font-size:28px}
.row{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:16px;padding:18px 24px}
.rl{font-size:28px;font-weight:600}.pill{color:#0B1F3A;font-size:24px;font-weight:600;padding:6px 20px;border-radius:999px}
.cta{margin-top:auto;color:#0B1F3A;border-radius:28px;padding:28px 40px;display:flex;flex-direction:column;gap:8px;position:relative}
.c1{font-size:30px;font-weight:600}.c2{font-weight:800;font-size:50px}.c3{font-size:24px;font-weight:600}'''
# vertical reel scenes 1080x1920
def scene(kind,p):
    a=p['accent']
    base=f'<div class="s" style="--a:{a}"><div class="ring2" style="border-color:{a}"></div>'
    if kind=="hook":
        return base+f'<div class="brand2">MICROGENN</div><div class="tag2" style="background:{a}">{p["product"]}</div><div class="big">{p["headline"]}</div></div>'
    if kind=="solve":
        rows="".join(f'<div class="row2"><span>{p["r"+str(i)]}</span><em style="background:{a}">{p["v"+str(i)]}</em></div>' for i in (1,2,3))
        return base+f'<div class="tag2" style="background:{a}">{p["product"]}</div><div class="mid">{p["tagline"]}</div><div class="panel2"><b>{p["panel-title"]}</b>{rows}</div></div>'
    return base+f'<div class="brand2">MICROGENN</div><div class="mid">Hotel software since 2002<br>1000+ hotels trust us</div><div class="cta2" style="background:{a}"><div>WhatsApp us for a FREE demo</div><strong>8825792662<br>9952511119</strong><span>microgenn.com</span></div></div>'
CSS2='''body{margin:0}
.s{width:1080px;height:1920px;box-sizing:border-box;background:#0B1F3A;color:#fff;padding:90px 80px;display:flex;flex-direction:column;justify-content:center;gap:60px;position:relative;overflow:hidden;font-family:Inter,sans-serif}
.ring2{position:absolute;right:-260px;top:-260px;width:760px;height:760px;border-radius:50%;border:90px solid;opacity:.16}
.brand2{font-weight:800;font-size:44px;letter-spacing:6px;position:relative}
.tag2{align-self:flex-start;color:#0B1F3A;font-weight:700;font-size:44px;padding:14px 36px;border-radius:999px;position:relative}
.big{font-weight:800;font-size:112px;line-height:1.05;position:relative}
.mid{font-weight:700;font-size:70px;line-height:1.2;position:relative}
.panel2{background:#F4F7FB;color:#0B1F3A;border-radius:40px;padding:44px;display:flex;flex-direction:column;gap:26px;position:relative}
.panel2 b{font-size:46px;font-weight:800}
.row2{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:24px;padding:28px 34px;font-size:42px;font-weight:600}
.row2 em{font-style:normal;color:#0B1F3A;font-size:36px;padding:8px 28px;border-radius:999px}
.cta2{color:#0B1F3A;border-radius:40px;padding:50px;display:flex;flex-direction:column;gap:20px;font-size:44px;font-weight:600;position:relative}
.cta2 strong{font-size:84px;font-weight:800;line-height:1.1}.cta2 span{font-size:40px}'''
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for n in names:
        p=props(n)
        pg=b.new_page(viewport={"width":1080,"height":1350})
        pg.set_content(f"<style>{CSS}</style>{poster(p)}"); pg.screenshot(path=f"out/poster_{n}.png"); pg.close()
        for k in ("hook","solve","cta"):
            pg=b.new_page(viewport={"width":1080,"height":1920})
            pg.set_content(f"<style>{CSS2}</style>{scene(k,p)}"); pg.screenshot(path=f"out/reel_{n}_{k}.png"); pg.close()
    b.close()
print("done")
