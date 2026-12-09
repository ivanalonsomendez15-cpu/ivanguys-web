from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
import json, uuid, shutil
import tempfile

root=Path(__file__).resolve().parents[1]
html=(root/'gridlock/GRIDLOCK.html').read_text()
assert '<title>GRIDLOCK — V16.0</title>' in html
html=html.replace('<script src="https://unpkg.com/peerjs@1/dist/peerjs.min.js"></script>','<script>Object.defineProperty(window,"localStorage",{value:(()=>{const s={};return {getItem:k=>s[k]??null,setItem:(k,v)=>s[k]=String(v),removeItem:k=>delete s[k]}})()});</script>').replace("@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Share+Tech+Mono&display=swap');",'')
items=[]; credits=6000
names=['HIERRO','ESPECTRO','FORJA','EXCLUSIVA // 2026-12-06','RELIQUIA // 2026-12-06']
cases=[]
for j,title in enumerate(names):
 c={'id':f'case-{j}','title':title,'price':[1800,2500,3200,4500,6000][j],'week_start':None if j<3 else '2026-12-06','skins':[{'id':f'skin-{j}-{k}','name':title+' · '+['Ceniza','Órbita','Vértigo','Prisma','Pulso','Fénix','Eclipse','Ω'][k],'rarity':1 if k<3 else 2 if k<5 else 3 if k<7 else 4,'hue':(j*71+k*137)%360} for k in range(8)]};cases.append(c)
other={'id':'fakesale','skin_id':'skin-0-7','name':'HIERRO · Ω','rarity':4,'hue':120,'price':1200,'mine':False}
with tempfile.TemporaryDirectory() as temp, sync_playwright() as pw:
 tmp=Path(temp); out=root/'studio/assets'; out.mkdir(parents=True,exist_ok=True)
 chrome=shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
 b=pw.chromium.launch(executable_path=chrome,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);pg=b.new_page(viewport={'width':1600,'height':900});errors=[];pg.on('pageerror',lambda e: errors.append(str(e)));pg.on('dialog',lambda d:d.accept())
 def route(r):
  global credits
  if 'supabase.co' not in r.request.url:return r.abort()
  q=r.request.post_data_json or {};out={}
  if '/auth/v1/token' in r.request.url:out={'access_token':'test-token','refresh_token':'test-refresh'}
  elif '/rest/v1/rpc/' in r.request.url:
   a=q['action'];x=q['args']
   if a=='state':out={'credits':credits,'daily_available':True,'week':'2026-12-06','next_rotation':'2026-12-13T00:00:00+01:00','cases':cases,'inventory':items,'listings':[other]+[{**i,'mine':True} for i in items if i['price'] is not None],'history':[],'creator_available':False,'creator':False,'creator_catalog':[]}
   elif a=='open':
    c=next(c for c in cases if c['id']==x['case_id']);credits-=c['price'];s=c['skins'][-1];i={**s,'id':str(uuid.uuid4()),'skin_id':s['id'],'price':None};items.append(i);out={'message':'Skin obtenida','item':{**s,'item_id':i['id']}}
   elif a=='list':next(i for i in items if i['id']==x['item_id'])['price']=x['price'];out={'message':'Anuncio publicado'}
   elif a=='buy':credits-=other['price'];items.append({**other,'price':None});out={'message':'Compra completada'}
  r.fulfill(status=200,content_type='application/json',body=json.dumps(out),headers={'Access-Control-Allow-Origin':'*'})
 pg.route('https://**/*',route);pg.set_content(html,wait_until='load');pg.wait_for_timeout(500);assert not errors,errors
 pg.evaluate('showConfig();gm16Open()');pg.get_by_placeholder('Correo de IVANGUYS').fill('test@example.invalid');pg.get_by_placeholder('Contraseña',exact=True).fill('testpassword');pg.locator('#gm16auth button[type=submit]').click();pg.wait_for_selector('#gm16body .gm-card');assert pg.locator('#gm16body .gm-card').count()==5
 pg.screenshot(path=str(tmp/'cases.png'));pg.get_by_role('button',name='COMPRAR Y ABRIR').first.click();pg.wait_for_function("gm16.state.inventory.length===1 && !gm16.busy")
 pg.get_by_role('button',name='CERRAR RESULTADO').click();pg.get_by_role('button',name='INVENTARIO',exact=True).click();pg.get_by_role('button',name='EQUIPAR',exact=True).click();assert pg.evaluate('cachedSkin.id.startsWith("online-")');pg.get_by_placeholder('Precio de venta').fill('2499');pg.get_by_role('button',name='PONER EN VENTA').click();pg.wait_for_function('gm16.state.inventory[0].price===2499 && !gm16.busy')
 pg.get_by_role('button',name='MERCADO GLOBAL',exact=True).click();pg.screenshot(path=str(tmp/'market.png'));pg.get_by_role('button',name='COMPRAR',exact=True).click();pg.wait_for_function('gm16.state.inventory.length===2 && !gm16.busy')
 pg.get_by_role('button',name='INVENTARIO',exact=True).click();pg.screenshot(path=str(tmp/'inventory.png'));assert not errors,errors;b.close()
 for name in ['cases','market','inventory']:
  im=Image.open(tmp/(name+'.png')).convert('RGB');assert im.size==(1600,900);im.save(out/('gridlock-v16-'+name+'.webp'),quality=84,method=6)
 im=Image.open(tmp/'cases.png').convert('RGBA');ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov);d.rectangle((0,665,1600,900),fill=(6,12,20,245));d.rectangle((0,665,1600,671),fill=(105,224,190,255));f='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f2='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';d.text((72,695),'GRIDLOCK XVI',font=ImageFont.truetype(f2,34),fill=(142,208,195,255));d.text((70,732),'EXCHANGE',font=ImageFont.truetype(f,96),fill=(235,248,244,255));d.text((75,847),'CAJAS · INVENTARIO · MERCADO GLOBAL  /  CAPTURA DE PRUEBA',font=ImageFont.truetype(f2,23),fill=(174,191,200,255));Image.alpha_composite(im,ov).convert('RGB').save(out/'gridlock-v16-cover.webp',quality=85,method=6)
 print('PASS: 4 WebP assets, 1600 x 900, actual UI with simulated API.')
