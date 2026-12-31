from playwright.sync_api import sync_playwright as S
U='http://localhost:8130/'
with S() as p:
    b=p.chromium.launch()
    for w,h in((1280,800),(390,844),(340,640)):
        c=b.new_context(viewport={'width':w,'height':h},timezone_id='America/Chicago',has_touch=w<700);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:e.append(m.text) if m.type=='error' else None);g.on('response',lambda r:e.append(r.url) if r.status>=400 else None)
        g.goto(U);g.wait_for_timeout(900);sh=lambda n,f=False:g.screenshot(path=f'/tmp/l{w}{n}.png',full_page=f)
        fit=lambda:g.evaluate('document.documentElement.scrollWidth<=innerWidth');sub=lambda:g.locator('#sub').inner_text()
        sh('a');sh('full',True);R=[sub(),fit()]
        g.fill('#fzip','60540');g.select_option('#fage','3');g.click('#find .btn');g.wait_for_timeout(700);sh('b');R+=[sub()]
        if w<700:g.click('#open');g.wait_for_timeout(200);sh('f')
        g.select_option('#miles','10');g.select_option('#max','50');R+=[g.locator('#cards .card').count()]
        if w<700:g.click('#apply')
        g.wait_for_timeout(500);R+=[sub(),g.locator('#hint').inner_text()]
        g.locator('#cards .hb').first.click();g.locator('#cards h3 button').first.click();g.wait_for_timeout(400);sh('d');R+=[g.evaluate('location.hash')];g.click('[data-shut]');g.wait_for_timeout(200);R+=[g.evaluate('location.hash')]
        g.click('nav [data-v=events]');g.wait_for_timeout(300);sh('e');R+=[sub()];g.locator('#cards .hb').first.click();g.click('nav [data-v=mylist]');g.wait_for_timeout(300);g.locator('[data-did]').first.click();g.wait_for_timeout(300);sh('m');R+=[sub(),fit()]
        g.reload();g.wait_for_timeout(700);R+=['reload:',sub()]
        g.goto(U+'#lb-047');g.reload();g.wait_for_timeout(700);R+=[g.locator('#dt').inner_text(),fit()];print(w,R,e)
    # future dates
    for d in('2027-01-02T10:00:00-06:00','2027-02-15T10:00:00-06:00'):
        g=b.new_context(viewport={'width':1280,'height':800},timezone_id='America/Chicago').new_page();g.clock.set_fixed_time(d);g.goto(U+'#events');g.wait_for_timeout(700);r=[d[:10],g.locator('#sub').inner_text(),'NY banner',g.locator('#ny').is_visible()];g.goto(U+'#lb-007');g.wait_for_timeout(500);print(r,g.locator('#dc dl').inner_text()[:40].replace('\n',' '),'|',g.locator('.warn').inner_text())
