import json,re,os
from playwright.sync_api import sync_playwright as S
from urllib.parse import urljoin
R='web';H=[os.path.join(d,f) for d,_,fs in os.walk(R) for f in fs if f.endswith('.html')]
dead=set();T=[];
for f in H:
    h=open(f).read();T.append(re.search('<title>(.*?)</title>',h)[1])
    for l in re.findall(r'(?:href|src)="(/[^"#]*)',h):
        q=R+l+('index.html' if l.endswith('/') else '')
        if not os.path.exists(q):dead.add(l)
    for j in re.findall(r'ld\+json">(.*?)</script>',h):json.loads(j)
    assert h.count('<h1')==1,f
print(len(H),'dead',dead,'duplicate titles',len(T)-len(set(T)),'longest',max(map(len,T)))
with S() as p:
    b=p.chromium.launch();U='http://localhost:8131'
    for w,h in((1280,900),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('response',lambda r:e.append(r.url) if r.status>=400 else None)
        for i,u in enumerate(('/places/cubhouse-indoor-playground-oak-park/','/indoor-play-spaces/','/new-years-day-with-kids/','/events/','/')):
            g.goto(U+u);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/p{w}{i}.png');assert g.evaluate('document.documentElement.scrollWidth<=innerWidth'),u
        g.goto(U+'/places/cubhouse-indoor-playground-oak-park/');g.get_by_text('Hours and save').click();g.wait_for_timeout(700);print(w,g.locator('#dt').inner_text(),e)
    g=b.new_context(java_script_enabled=False).new_page();g.goto(U);print('without scripts, links:',g.locator('#cards a').count())
    n=b.new_page(viewport={'width':1200,'height':630});n.goto(U);n.wait_for_timeout(600);n.evaluate("()=>{const s=document.querySelector('.bucket').outerHTML;document.body.innerHTML='<div style=\"position:fixed;inset:0;background:#ffd34d;overflow:hidden\"><div style=\"position:absolute;left:64px;top:120px;width:600px\"><h1 style=\"font-size:78px\">Little Bucket List</h1><p style=\"font-size:34px;line-height:1.3;margin-top:24px\">Things to do with kids near Chicago</p></div><div style=\"position:absolute;right:20px;top:40px;width:560px\">'+s+'</div></div>'}");n.wait_for_timeout(400);n.screenshot(path='site/share.jpg',type='jpeg',quality=88)
