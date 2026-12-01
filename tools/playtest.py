from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':1280,'height':720})
    errs=[];pg.on('console',lambda m: errs.append(m.type+': '+m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
    pg.goto('http://localhost:18477/index.html');pg.wait_for_function('window.__audioReady')
    pg.screenshot(path='shots/start_screen.png')
    print('btn:',pg.inner_text('#go'))
    pg.click('#go',force=True);pg.wait_for_timeout(3000)
    print('t after 3s:',pg.evaluate('document.getElementById("au").currentTime'), 'paused',pg.evaluate('document.getElementById("au").paused'))
    # fps
    for seek in (20,37,60,100):
        pg.evaluate(f'document.getElementById("au").currentTime={seek}');pg.wait_for_timeout(300)
        fps=pg.evaluate('new Promise(r=>{let n=0,t0=performance.now();function f(){n++;if(performance.now()-t0<2000)requestAnimationFrame(f);else r(n/2)}requestAnimationFrame(f)})')
        print('seek',seek,'fps~',fps)
    pg.evaluate('document.getElementById("au").currentTime=118.5');pg.wait_for_timeout(7500)
    print('end overlay hidden?',pg.evaluate('document.getElementById("end").classList.contains("hide")'))
    pg.screenshot(path='shots/end_screen.png')
    pg.click('#replay',force=True);pg.wait_for_timeout(1500)
    print('replay t',pg.evaluate('document.getElementById("au").currentTime'))
    print('errors',errs)
    b.close()
