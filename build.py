"""Turns the spreadsheet into the website's data files. Run: python3 build.py file.xlsx"""
import openpyxl,json,re,sys,datetime
X=sys.argv[1];w=openpyxl.load_workbook(X);Z=json.load(open('zips.json'))
def rows(s):
    s=w[s];H=[c.value for c in s[5]][1:]
    return [dict(zip(H,[c.value for c in r][1:])) for r in s.iter_rows(min_row=6) if r[1].value]
CAT={'Indoor play':'play','Museums & experiences':'museum','Fun dining':'food','Animals & farms':'animals','Nature & gardens':'nature','Family entertainment':'fun'}
day=lambda d:d.strftime('%Y-%m-%d') if isinstance(d,(datetime.date,datetime.datetime)) else (str(d)[:10] if d else None)
def hours(t):
    o={}
    for d,a,b in re.findall(r'(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*day (\d\d:\d\d)-(\d\d:\d\d)',str(t or '')): o.setdefault(d,[]).append([a,b])
    return o
def url(u): return u if u and re.match(r'https?://',str(u)) else None
def ampm(t):
    if not t: return t
    f=lambda m:(lambda h,n:f"{h%12 or 12}{':'+n if n!='00' else ''} {'AM' if h%24<12 else 'PM'}")(int(m[1]),m[2])
    return re.sub(r'(\d\d):(\d\d)',f,str(t)).replace('–',' to ') if re.search(r'\d\d:\d\d',str(t)) else t
P=[]
for r in rows('Places'):
    cost=r['Price basis / restrictions'];z=str(r['ZIP'])
    p=dict(id=r['Place ID'].lower(),name=r['Place name'].strip().split(' | ')[0],cat=CAT[r['Category']],inside=r['Setting']=='Indoor',town=r['City'],address=r['Full address'],zip=z,at=Z.get(z),phone=r['Phone'],
      ages=[r['Min age (years)'],r['Max age (years)']],child=[r['Child weekday ($)'],r['Child weekend ($)']],adult=[r['Adult weekday ($)'],r['Adult weekend ($)']],
      cost=None if cost=='Price not verified' else cost,book=None if str(r['Reservation']).startswith('Check') and r['Reservation']=='Check' else r['Reservation'],hours=hours(r['Listed hours (not holiday verified)']),
      newYear=None if r['Jan 1, 2027 holiday status']=='Not checked' else ampm(r['Jan 1, 2027 holiday status']),site=url(r['Source page URL']),listing=r['Research status']=='Public listing source',checked=day(r['Checked on']))
    P.append(p)
seen=set()
for p in P:
    k=re.sub(r"[^a-z0-9]+",'-',p['name'].lower().replace("'",'').replace('’','').replace('&','and')).strip('-');t=re.sub(r'[^a-z]+','-',p['town'].lower())
    if t not in k: k+='-'+t
    assert k not in seen,k
    seen.add(k);p['slug']=k
B={p['id']:p for p in P}
# Notes in the spreadsheet that change what a price means
B['lb-087']['free']='Free for Chicago residents';B['lb-078']['give']=True;B['lb-099']['free']='Free entry, rides cost extra'
B['lb-007']['next']={'from':'2027-01-02','child':[9,9],'adult':[9,9],'cost':'Nonresident price per person'}
Y=json.load(open('parties.json'))
assert not set(Y)-set(B)
for k,v in Y.items(): B[k]['party']=v
E=[dict(id=r['Event ID'].lower(),place=r['Place ID'].lower() if r['Place ID'] else None,name=r['Event name'],venue=r['Venue'],town=r['City'],start=day(r['Start date']),end=day(r['End date']),when=ampm(r['Listed schedule']),cost=r['Admission'],book=r['Reservation'],site=url(r['Source URL']),note=r['Notes'],checked=day(r['Checked on'])) for r in rows('Events')]
# Checks: stop instead of publishing something broken
bad=[p['id'] for p in P if not(p['name'] and p['address'] and ', IL ' in p['address'] and p['at'] and p['site'])]
assert not bad,('incomplete places',bad);assert len(B)==len(P);assert all(e['start']<=e['end'] for e in E)
line=lambda L:'[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in L)+'\n]\n'
open('site/data/places.json','w').write(line(P));open('site/data/events.json','w').write(line(E));json.dump(Z,open('site/data/zips.json','w'),separators=(',',':'))
print(len(P),'places',len(E),'events')
