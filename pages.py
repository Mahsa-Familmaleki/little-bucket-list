"""Makes the public website in web/: the app plus one plain page per place, type and town. Run: python3 pages.py [https://your-domain]"""
import json,html,shutil,sys,re,os,math,datetime
SITE=(sys.argv[1].rstrip('/') if len(sys.argv)>1 else '')
P=json.load(open('site/data/places.json'));EV=json.load(open('site/data/events.json'));B={p['id']:p for p in P};e=lambda s:html.escape(str(s))
TODAY=datetime.date.today().isoformat()
P=[{**p,**p['next']} if p.get('next') and TODAY>=p['next']['from'] else p for p in P];EV=[v for v in EV if v['end']>=TODAY]
KIND={'play':('Indoor play spaces','indoor-play-spaces','an indoor play space','LocalBusiness'),'museum':('Museums and experiences for kids','museums-for-kids','a museum or experience','TouristAttraction'),'food':('Family restaurants kids love','family-restaurants','a family restaurant','Restaurant'),'animals':('Zoos, farms and animals','zoos-and-farms','a place to see animals','TouristAttraction'),'nature':('Gardens and nature','gardens-and-nature','a garden or nature spot','TouristAttraction'),'fun':('Family entertainment','family-entertainment','a family entertainment spot','LocalBusiness')}
cash=lambda n:'$'+(f'{n:.2f}' if n%1 else str(int(n)));yr=lambda n:f'{round(n*12)} months' if 0<n<1 else str(int(n))
def addr(a):
    m=re.match(r'(?:(.*), )?([^,]+), IL(?: (\d{5}))?',a)
    return {'@type':'PostalAddress',**({'streetAddress':m[1]} if m[1] else {}),'addressLocality':m[2],'addressRegion':'IL',**({'postalCode':m[3]} if m[3] else {}),'addressCountry':'US'}
def date(d): x=datetime.date.fromisoformat(d);return f'{x:%B} {x.day}, {x.year}'
def tot(p): t=[None if p['child'][i] is None or p['adult'][i] is None else p['child'][i]+2*p['adult'][i] for i in(0,1)];return t
def price(p):
    a,b=tot(p)
    if p.get('free'): return p['free']
    if a==0: return 'Free entry'
    if a is not None: return (cash(a) if a==b else f'{cash(a)} to {cash(b)}')+(' suggested' if p.get('give') else '')+' for one child and two adults'
    if p['child'][0] is not None: c=p['child'];return (cash(c[0]) if c[0]==c[1] else f'{cash(c[0])} to {cash(c[1])}')+' per child'
def ages(p):
    a,b=p['ages']
    if a is None and b is None: return None
    if a is None: return f'up to age {b}'
    if b is None: return f'{yr(a)} and up'
    return f'{yr(a)} to {b} years' if 0<a<1 else f'ages {yr(a)} to {b}'
def far(p,q): r=math.pi/180;a,b=p['at'],q['at'];x=math.sin((b[0]-a[0])*r/2)**2+math.cos(a[0]*r)*math.cos(b[0]*r)*math.sin((b[1]-a[1])*r/2)**2;return 7918*math.asin(math.sqrt(x))
near=lambda p:sorted((q for q in P if q['id']!=p['id']),key=lambda q:(far(p,q),q['name']))[:6]
rich=lambda p:bool(price(p) or ages(p) or p['newYear'] or p.get('party'))
def summary(p):
    s=f"{p['name']} is {KIND[p['cat']][2]} in {p['town']}, Illinois."
    if ages(p): s+=f" It is listed for {ages(p)}."
    pr=price(p)
    if pr: s+=(f' {pr}.' if pr.startswith('Free') else f' The price is {pr}.')
    return s
CSS=re.search(r'<style>\n(@font-face.*?)</style>',open('site/index.html').read(),re.S)[1].replace('url(fonts/','url(/fonts/')+'''
header{background:var(--sun)}header .w{display:flex;align-items:center;justify-content:space-between;min-height:72px;gap:12px}.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--leaf);font:800 23px/1 Grandstander,sans-serif}.logo img{width:38px}
main{padding:22px 0 50px}.cr{font-size:15px;color:var(--soft);padding-bottom:6px}.cr a{display:inline-block;padding:8px 0}h1{font-size:clamp(33px,5vw,52px);color:var(--leaf);margin:6px 0 14px}.big{font-size:19px;max-width:42em}h2{margin:36px 0 14px}
.warn{background:#fff0c2;border-radius:14px;padding:12px 16px;margin-top:18px;max-width:46em}dl{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 24px;background:var(--mint);border-radius:20px;padding:22px;margin:22px 0}dt{color:var(--soft);font-size:15px}dd{margin:0;font-weight:650}
.act{display:flex;flex-wrap:wrap;gap:10px}ul.l{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}ul.l li{border:2px solid var(--line);border-radius:18px;padding:16px;position:relative}ul.l li:hover{border-color:var(--leaf)}ul.l a{font:750 18px/1.2 Grandstander,sans-serif;text-decoration:none}ul.l a::after{content:"";position:absolute;inset:0}ul.l p{color:var(--soft);font-size:15px;margin-top:5px}.q h3{font-size:20px;margin:18px 0 5px}.q p{max-width:44em}
footer{background:var(--leaf);color:#fff;padding:30px 0 36px}footer a{color:#fff;display:inline-block;padding:7px 16px 7px 0}footer p{margin-bottom:10px}@media(max-width:860px){dl,ul.l{grid-template-columns:1fr 1fr}}@media(max-width:560px){dl,ul.l{grid-template-columns:1fr}.act .btn{width:100%}header .btn{display:none}}
'''
shutil.rmtree('web',ignore_errors=True);shutil.copytree('site','web');open('web/pages.css','w').write(CSS)
LOGO=re.search(r'<svg viewBox="0 0 64 64".*?</svg>',open('site/index.html').read(),re.S)[0].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ');open('web/logo.svg','w').write(LOGO)
LAST=max(p['checked'] for p in P);made=[]
TOWNS={}
for p in P: TOWNS.setdefault(p['town'],[]).append(p)
TOWNS={t:l for t,l in sorted(TOWNS.items()) if len(l)>=3};tslug=lambda t:'things-to-do-with-kids-in-'+re.sub(r'[^a-z]+','-',t.lower())
def item(p): return f'<li><a href="/places/{p["slug"]}/">{e(p["name"])}</a><p>{e(p["town"])}'+(f', {e(ages(p))}' if ages(p) else '')+f'<br>{e(price(p) or "Ask for the price")}</p></li>'
FOOT='<p><strong>Browse by type</strong><br>'+''.join(f'<a href="/{k[1]}/">{e(k[0])}</a>' for k in KIND.values())+'</p><p><strong>Browse by town</strong><br>'+''.join(f'<a href="/{tslug(t)}/">{e(t)}</a>' for t in TOWNS)+'</p><p><strong>Popular lists</strong><br><a href="/free-things-to-do-with-kids/">Free places</a><a href="/birthday-party-places/">Birthday parties</a><a href="/events/">Events</a>'+('<a href="/new-years-day-with-kids/">Open New Year’s Day</a>' if TODAY<='2027-01-01' else '')+'<a href="/about/">About this list</a></p>'
def page(path,title,desc,body,ld=(),index=True,mod=LAST):
    u=f'{SITE}/{path}/' ;crumb={'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':SITE+'/'},{'@type':'ListItem','position':2,'name':title.split(':')[0].split(' | ')[0],'item':u}]}
    g=[*ld]+([crumb] if SITE else [])
    head=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc[:300])}">'+('' if index else '<meta name="robots" content="noindex,follow">')+(f'<link rel="canonical" href="{u}"><meta property="og:url" content="{u}"><meta property="og:image" content="{SITE}/share.jpg"><meta name="twitter:card" content="summary_large_image">' if SITE else '')+f'<meta property="og:type" content="website"><meta property="og:site_name" content="Little Bucket List"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc[:200])}"><link rel="icon" href="/logo.svg"><link rel="stylesheet" href="/pages.css">'+(f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script>' if g else '')+'</head><body>'
    os.makedirs(f'web/{path}',exist_ok=True)
    open(f'web/{path}/index.html','w').write(head+f'<header><div class="w"><a class="logo" href="/"><img src="/logo.svg" alt="">Little Bucket List</a><a class="btn" href="/">Find places near you</a></div></header><main class="w"><p class="cr"><a href="/">Home</a> / {e(title.split(":")[0].split(" | ")[0])}</p>{body}</main><footer><div class="w">{FOOT}<p>Information last checked {date(LAST)}. Always confirm before you go.</p></div></footer></body></html>')
    if index: made.append((path+'/',mod))
qa=lambda L:'<section class="q"><h2>Questions parents ask</h2>'+''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in L)+'</section>'
for p in P:
    d=summary(p);pr=price(p);ag=ages(p);t=f"{p['name']}"+('' if p['town'] in p['name'] else f", {p['town']}")+': '+(' and '.join(filter(None,['price' if pr else '','ages' if ag else ''])) or 'address and phone')
    F=[('Price',pr or 'Not confirmed yet'),('Ages',ag or 'Not listed'),('Where','Indoor' if p['inside'] else 'Outdoor or both'),('Address',p['address']),('Phone',p['phone']),('Booking',p['book'] or 'Ask them')]
    Q=[(f"How much does {p['name']} cost?",(f"{pr}." if pr else '')+(f" Details: {p['cost']}." if p['cost'] else ''))] if pr else []
    if ag: Q.append((f"What ages is {p['name']} for?",f"It is listed for {ag}."))
    Q.append((f"Is {p['name']} indoors?",'Yes, it is indoors, so it works on rainy and cold days.' if p['inside'] else 'It is outdoors, or a mix of indoors and outdoors. Check the weather first.'))
    y=p.get('party')
    if y: Q.append((f"Can you have a birthday party at {p['name']}?",f"Yes. {y['what']} {y['cost']+'.' if y['cost'] else 'Ask them for party prices.'}"))
    if p['newYear'] and TODAY<='2027-01-01': Q.append((f"Is {p['name']} open on New Year’s Day 2027?",p['newYear']+'.'))
    ld={'@type':KIND[p['cat']][3],'name':p['name'],'description':d,'telephone':p['phone'],'sameAs':p['site'],'address':addr(p['address'])}
    if p['listing']: ld.pop('sameAs')
    if tot(p)==[0,0] and not p.get('free') and not p.get('give'): ld['isAccessibleForFree']=True
    body=f'<h1>{e(p["name"])}</h1><p class="big">{e(d)}</p><p class="warn">Checked {date(p["checked"])}. Please confirm with them before you go.</p><dl>'+''.join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k,v in F if v)+f'</dl><div class="act"><a class="btn" href="{e(p["site"])}" rel="noopener">{"Public listing" if p["listing"] else "Visit their website"}</a><a class="btn l" href="/#{p["id"]}">Hours and save to my list</a></div>{qa(Q)}<h2>More places near {e(p["town"])}</h2><ul class="l">{"".join(map(item,near(p)))}</ul>'
    page('places/'+p['slug'],t+' | Little Bucket List',d,body,[ld],rich(p),p['checked'])
def listing(path,h1,intro,L,extra='',title=None):
    page(path,(title or h1)+' | Little Bucket List',intro,f'<h1>{e(h1)}</h1><p class="big">{e(intro)}</p><p class="warn">Last checked {date(LAST)}. Please confirm before you go.</p>{extra}<h2>{len(L)} places</h2><ul class="l">{"".join(map(item,L))}</ul>',[{'@type':'ItemList','name':h1,'numberOfItems':len(L),'itemListElement':[{'@type':'ListItem','position':i+1,'name':p['name'],**({'url':f'{SITE}/places/{p["slug"]}/'} if SITE else {})} for i,p in enumerate(L)]}])
known=lambda L:sorted([p for p in L if tot(p)[0] is not None],key=lambda p:max(tot(p)))
for k,(n,s,_,_) in KIND.items():
    L=sorted([p for p in P if p['cat']==k],key=lambda p:(not price(p),p['name']));K=[p for p in known(L) if not p.get('give')];T=sorted({p['town'] for p in L},key=lambda t:-sum(p['town']==t for p in L))[:3]
    i=f'{len(L)} places in the Chicago area: {n[0].lower()+n[1:]}, in towns including {T[0]}, {T[1]} and {T[2]}.'+(f' The lowest confirmed family price is {K[0]["name"]} in {K[0]["town"]}: {price(K[0])[0].lower()+price(K[0])[1:]}.' if K else '')
    listing(s,n+' near Chicago',i,L)
for t,L in TOWNS.items():
    c={};[c.__setitem__(p['cat'],c.get(p['cat'],0)+1) for p in L];ins=sum(p['inside'] for p in L)
    listing(tslug(t),f'Things to do with kids in {t}, Illinois',f'We list {len(L)} places for families in {t}. {"All of them are" if ins==len(L) else f"{ins} of them is" if ins==1 else f"{ins} of them are"} indoors. They include {L[0]["name"]}, {L[1]["name"]} and {L[2]["name"]}.',sorted(L,key=lambda p:(not price(p),p['name'])),title=f'{len(L)} things to do with kids in {t}, IL')
Y=sorted([p for p in P if p.get('party')],key=lambda p:(not p['party']['cost'],p['town'],p['name']));cy=[p for p in Y if p['party']['cost']]
page('birthday-party-places','Kids birthday party places near Chicago | Little Bucket List',f'{len(Y)} places near Chicago that host birthday parties for young children, with party prices for {len(cy)} of them.',f'<h1>Kids birthday party places near Chicago</h1><p class="big">We found {len(Y)} places near Chicago that host birthday parties for young children. {len(cy)} of them show a party price.</p><p class="warn">Checked December 31, 2026. Prices and packages change, so confirm before you book.</p><h2>{len(Y)} party places</h2><ul class="l">'+''.join(f'<li><a href="/places/{p["slug"]}/">{e(p["name"])}</a><p>{e(p["town"])}<br><strong>{e(p["party"]["cost"] or "Ask for party prices")}</strong><br>{e(p["party"]["what"])}</p></li>' for p in Y)+'</ul>'+qa([('How early should I book a birthday party?','It depends on the place. The Exploritorium in Skokie suggests asking at least 12 weeks before your date.'),('What do birthday party packages include?','Many include a table or private room, playtime, and a party host. Some include food. Check the package before you pay a deposit.')]),[{'@type':'ItemList','name':'Kids birthday party places near Chicago','numberOfItems':len(Y),'itemListElement':[{'@type':'ListItem','position':i+1,'name':p['name'],**({'url':f'{SITE}/places/{p["slug"]}/'} if SITE else {})} for i,p in enumerate(Y)]}])
fr=[p for p in P if tot(p)==[0,0] or p.get('free')]
listing('free-things-to-do-with-kids','Free things to do with kids near Chicago',f'{len(fr)} places have free entry, some with conditions: '+', '.join(p['name'] for p in fr[:-1])+f' and {fr[-1]["name"]}.',fr,'<section class="q"><h2>What free means at each place</h2>'+''.join(f'<h3>{e(p["name"])}</h3><p>{e(p["cost"])}.</p>' for p in fr)+'</section>')
if TODAY<='2027-01-01':
    op=[p for p in P if str(p['newYear']).startswith('Open')];cl=[p for p in P if p['newYear']=='Closed']
    listing('new-years-day-with-kids','What’s open for kids on New Year’s Day 2027 near Chicago',f'{len(op)} places on our list say they are open on January 1, 2027, and {len(cl)} say they are closed. We could not confirm the rest, so call first.',op,'<section class="q"><h2>Hours on January 1, 2027</h2>'+''.join(f'<h3>{e(p["name"])}, {e(p["town"])}</h3><p>{e(p["newYear"])}</p>' for p in op)+'<h3>Closed on January 1</h3><p>'+e(', '.join(f'{p["name"]} ({p["town"]})' for p in cl))+'.</p></section>')
def evld(v):
    a={'@type':'PostalAddress','addressLocality':v['town'],'addressRegion':'IL','addressCountry':'US'}
    if v['place']: a=addr(B[v['place']]['address'])
    return {'@type':'Event','name':v['name'],'startDate':v['start'],'endDate':v['end'],'eventAttendanceMode':'https://schema.org/OfflineEventAttendanceMode','location':{'@type':'Place','name':v['venue'],'address':a}}
page('events','Family events near Chicago | Little Bucket List',f'{len(EV)} family events near Chicago with dates, cost and booking.','<h1>Family events near Chicago</h1><p class="big">Seasonal and special events for families, with dates and cost.</p>'+''.join(f'<h2>{e(v["name"])}</h2><p class="big">{e(v["venue"])}, {e(v["town"])}. {date(v["start"]) if v["start"]==v["end"] else date(v["start"])+" to "+date(v["end"])}.</p><dl><div><dt>Cost</dt><dd>{e(v["cost"])}</dd></div><div><dt>Times</dt><dd>{e(v["when"])}</dd></div><div><dt>Booking</dt><dd>{e(v["book"])}</dd></div></dl><a class="btn l" href="{e(v["site"])}" rel="noopener">See the event page</a>' for v in EV),[evld(v) for v in EV])
np=sum(price(p) is not None for p in P)
page('about','About this list | Little Bucket List','How Little Bucket List collects and checks its information about places for young children near Chicago.',f'<h1>About this list</h1><p class="big">Little Bucket List is a free guide to {len(P)} places for families with young children in the Chicago area of Illinois.</p><section class="q"><h2>How we collect information</h2><p>We use each place’s own website or a public listing, and we show the date we last checked. {np} places have a price so far. When we can’t confirm something, we say so.</p><h2>How we show prices</h2><p>Family prices are for one child and two adults, without tax, food, parking or extras.</p><h2>Photos</h2><p>Our photos are AI-made illustrations. They don’t show the real places.</p><h2>Privacy</h2><p>There is no account and we don’t use ads or tracking. Your bucket list, ZIP code and filters stay in your own browser and are not sent to us. The company that hosts this website may keep basic visit records, such as IP addresses, to run and protect it. Links to other websites follow their own privacy rules.</p></section>')
page('404','Page not found | Little Bucket List','This page is not here.','<h1>This page isn’t here</h1><p class="big">It may have moved. Let’s find something fun instead.</p><p style="margin-top:20px"><a class="btn" href="/">Find places near you</a></p>',index=False);shutil.move('web/404/index.html','web/404.html');os.rmdir('web/404')
# Home page: same app, plus a plain list that search engines can read before the app starts
h=open('web/index.html').read()
def r(a,b):
    global h
    assert a in h,a[:50]; h=h.replace(a,b,1)
r('<title>Little Bucket List</title>','<title>Things to do with kids near Chicago | Little Bucket List</title>');h=re.sub(r'<meta name="claude:search"[^>]*>\n','',h)
r('<script>\n{','<script>window.PAGES=true</script><script>\n{');r('id="sub" role="status">Loading places…',f'id="sub" role="status">{len(P)} places')
r('id="cards"></ul>','id="cards">'+''.join(f'<li><a href="/places/{p["slug"]}/">{e(p["name"])}</a>, {e(p["town"])}</li>' for p in P)+'</ul>')
r('</div></div></footer>','</div><div class="br" style="grid-column:1/-1">'+FOOT.replace('<a ','<a style="color:#fff;display:inline-block;padding:7px 16px 7px 0" ')+'</div></div></footer>')
g={'@context':'https://schema.org','@type':'WebSite','name':'Little Bucket List','description':'Places and events for families with young children in the Chicago area.',**({'url':SITE+'/'} if SITE else {})}
r('</style></head>','</style>'+(f'<link rel="canonical" href="{SITE}/"><meta property="og:url" content="{SITE}/"><meta property="og:image" content="{SITE}/share.jpg"><meta name="twitter:card" content="summary_large_image">' if SITE else '')+f'<script type="application/ld+json">{json.dumps(g)}</script></head>');open('web/index.html','w').write(h)
u=lambda p:(SITE or '')+'/'+p
open('web/robots.txt','w').write('User-agent: *\nAllow: /\n'+(f'\nSitemap: {SITE}/sitemap.xml\n' if SITE else ''))
if SITE: open('web/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u(p)}</loc><lastmod>{m}</lastmod></url>' for p,m in [('',LAST)]+made)+'</urlset>')
open('web/llms.txt','w').write(f'# Little Bucket List\n\n> A free guide to {len(P)} places and {len(EV)} events for families with young children in the Chicago area of Illinois. Last checked {date(LAST)}. Prices are for one child and two adults unless stated. Missing facts are marked, never guessed.\n\n## Lists\n\n'+'\n'.join(f'- [{k[0]}]({u(k[1])}/)' for k in KIND.values())+f'\n- [Free things to do]({u("free-things-to-do-with-kids")}/)\n- [Birthday party places]({u("birthday-party-places")}/)\n- [Events]({u("events")}/)\n- [How we check facts]({u("about")}/)\n\n## Places\n\n'+'\n'.join(f'- [{p["name"]}]({u("places/"+p["slug"])}/): {summary(p)}' for p in P)+'\n')
open('web/_headers','w').write('/data/*\n  Cache-Control: no-cache\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n')
print('pages',sum(len([f for f in fs if f.endswith('.html')]) for _,_,fs in os.walk('web')),'for Google',len(made)+1,'waiting for facts',sum(not rich(p) for p in P),'free',[p['name'] for p in fr])
