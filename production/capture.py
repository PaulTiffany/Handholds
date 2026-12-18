"""Record the original local demo builds in isolated headless Chromium with scripted inputs.
No accounts, models or external services involved in the demonstrations."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from bs4 import BeautifulSoup
import subprocess as sp,sys,math,threading,http.server,functools,json,datetime
out=Path('sources')
class Local(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def serve(directory,index=''):
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Local,directory=directory))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    return f'http://127.0.0.1:{server.server_port}/'+index
def record(name,rate):
    return sp.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(rate),'-i','-','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',str(out/(name+'.mp4'))],stdin=sp.PIPE)
def new(w,h,scale=1):
    pg=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=scale)
    pg.set_default_timeout(8000)
    return pg
def stills():
    for name in ['team','commons']:
        html=BeautifulSoup((out/(name+'.html')).read_text('utf8'),'html.parser')
        for elem in html.select('script,link[rel=preload],link[rel=preconnect]'):elem.decompose()
        base=html.new_tag('base',href='https://bgicommons.org/')
        html.head.insert(0,base)
        pg=new(1360,960,2)
        pg.set_content(str(html),wait_until='load',timeout=30000)
        pg.screenshot(path=str(out/(name+'.png')))
        if name=='team':
            pg.locator('.tw-ar-list').screenshot(path=str(out/'roster.png'))
        pg.close()
    pg=new(1300,920,1.75)
    pg.goto(serve('../come-to-AGI-26/BGI-Open-Build'))
    pg.locator('#boundary').screenshot(path=str(out/'boundary.png'))
    pg.locator('#grant').click()
    for i in range(6):pg.locator('#step').click()
    pg.locator('#flow').screenshot(path=str(out/'flow.png'))
    pg.close()
    pg=new(1250,820,1.6)
    for f in Path('sources/alpha/assets/diagrams').glob('*.svg'):
        pg.goto(f.resolve().as_uri())
        pg.locator('svg').screenshot(path=str(out/(f.stem+'.png')))
    pg.close()
def board():
    pg=new(920,800,2)
    pg.add_init_script('let seed=249;Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)')
    pg.clock.install(time=datetime.datetime(2026,6,24,12))
    pg.goto(serve('../chalked/surface'))
    pg.clock.pause_at(datetime.datetime(2026,6,24,12,0,5))
    box=pg.locator('canvas').bounding_box()
    enc=record('board',24)
    audit=[]
    for i in range(216):
        for j,x0,amp in [(0,120,41),(42,475,64)]:
            if j<=i<=j+37:
                u=(i-j)/37
                x=x0+275*u;y=245+amp*math.sin(2*math.pi*u)-64*u+32*(j>0)
                pg.mouse.move(box['x']+x,box['y']+y,steps=2)
                if i==j:pg.mouse.down()
                if i==j+37:pg.mouse.up()
        if i in (123,168):
            audit.append(pg.evaluate("()=>({humanErased:agentErase(marks[0].id),marks:marks.length,human:marks.filter(m=>!m.isAgent).length})"))
        if i==191:pg.mouse.click(box['x']+120,box['y']+245)
        pg.clock.run_for(42)
        enc.stdin.write(pg.screenshot(clip=box))
    audit.append(pg.evaluate("()=>({afterHumanErase:marks.length,human:marks.filter(m=>!m.isAgent).length})"))
    (out/'board-test.json').write_text(json.dumps(audit))
    enc.stdin.close();assert enc.wait()==0
    pg.close()
def game():
    pg=new(1920,824)
    pg.goto(serve('../stickerbook/web','static/index.html?mechanical=1').replace('static/index.html','index.html') if Path('../stickerbook/web/index.html').exists() else serve('work/demo','index.html?mechanical=1'))
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(out/'cover.png'))
    pg.locator('#cover-enter').click()
    pg.locator('.page-tile').first.wait_for()
    pg.wait_for_timeout(810)
    pg.screenshot(path=str(out/'gallery.png'))
    pg.locator('.page-tile').first.click()
    pg.wait_for_timeout(650)
    pg.screenshot(path=str(out/'farm.png'))
    print(pg.locator('.sticker').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.id)'))
    enc=record('game',24)
    history=[]
    def shot(x=None,y=None,n=1):
        for _ in range(n):
            enc.stdin.write(pg.screenshot(type='jpeg',quality=96))
            history.append([x,y])
    for kind,tx,ty in [('frog',920,525),('bird',470,203),('butterfly',1530,378)]:
        item=pg.locator('.tray-sticker[aria-label="Place '+kind+'"]')
        r=item.bounding_box();x=r['x']+r['width']/2;y=r['y']+r['height']/2
        pg.mouse.move(x,y);shot(x,y,6);pg.mouse.down()
        for i in range(38):
            u=.5-.5*math.cos(math.pi*(i+1)/38)
            px=x+(tx-x)*u;py=y+(ty-y)*u-140*math.sin(math.pi*u)
            pg.mouse.move(px,py)
            shot(px,py)
        pg.mouse.up();shot(None,None,10)
    pg.screenshot(path=str(out/'farm-after.png'))
    for target in ['frog','bird']:
        el=pg.locator('.sticker[data-id^="'+target+'"]').last
        el.dblclick(force=True);shot(None,None,28)
    print(pg.locator('.sticker').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.id)'))
    enc.stdin.close();assert enc.wait()==0
    (out/'gestures.json').write_text(json.dumps(history))
    pg.close()
if __name__=='__main__':
    import shutil
    dd=Path('work/demo');dd.mkdir(exist_ok=True)
    if not (dd/'static').exists():shutil.copytree('../stickerbook/web/static',dd/'static')
    shutil.copyfile(dd/'static/index.html',dd/'index.html')
    with sync_playwright() as p:
        b=p.chromium.launch()
        for f in (stills,board,game):
            if len(sys.argv)==1 or f.__name__ in sys.argv:
                print(f.__name__,flush=True)
                try:f()
                except Exception:
                    import traceback;traceback.print_exc()
        b.close()

