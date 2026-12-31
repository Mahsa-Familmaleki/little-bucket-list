from playwright.sync_api import sync_playwright as S
with S() as p:
    b=p.chromium.launch()
    for w,h in((1280,900),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('http://localhost:8131/');g.wait_for_timeout(800);g.locator('.bd').scroll_into_view_if_needed();g.wait_for_timeout(500);g.screenshot(path=f'/tmp/b{w}a.png');print(g.locator('#bdt').inner_text());g.click('#bdb');g.wait_for_timeout(900);g.screenshot(path=f'/tmp/b{w}b.png');print(w,g.locator('#ttl').inner_text(),g.locator('#sub').inner_text(),g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        g.get_by_role('button',name='Hyper Kidz Wheaton',exact=True).click();g.wait_for_timeout(300);t=g.locator('#dc dl').inner_text();print(t[t.index('Birthday'):][:220].replace('\n',' | '));g.get_by_text('See their party page').scroll_into_view_if_needed();g.screenshot(path=f'/tmp/b{w}c.png');g.click('[data-shut]');g.click('[data-off=party]');print(g.locator('#sub').inner_text(),e)
    g=b.new_page(viewport={'width':1280,'height':900});g.goto('http://localhost:8131/birthday-party-places/');g.wait_for_timeout(500);g.screenshot(path='/tmp/bpage.png')
