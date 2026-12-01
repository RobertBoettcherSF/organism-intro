import sys
from playwright.sync_api import sync_playwright
times=[float(x) for x in sys.argv[2].split(',')]
vp=sys.argv[1]  # WxH
w,h=map(int,vp.split('x'))
tag=sys.argv[3] if len(sys.argv)>3 else vp
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':w,'height':h})
    errs=[]
    pg.on('console',lambda m: errs.append(m.type+': '+m.text) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append('PAGEERR '+str(e)))
    for t in times:
        pg.goto(f'http://localhost:18477/index.html?t={t}')
        pg.wait_for_function('window.__ready===true')
        pg.wait_for_timeout(150)
        pg.screenshot(path=f'/workspace/biodome/shots/{tag}_t{t}.png')
    print('errors:',errs)
    b.close()
