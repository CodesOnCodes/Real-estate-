import json,sys,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as P
B=os.path.dirname(os.path.abspath(__file__))+'/assets/'
def get(url,p=None):
    if p and os.path.exists(p): return
    for n in range(3):
        try:
            d=u.urlopen(u.Request(url,headers={'User-Agent':'asset-fetch/1.0'}),timeout=120).read();break
        except Exception as e:
            if n==2: print('FAIL',url,e); return
    if not p: return d
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d)
def safe(root,rel):
    p=os.path.realpath(os.path.join(root,rel)); assert p.startswith(os.path.realpath(root)+'/'); return p
def job(s):
    try: return job_(s)
    except Exception as e: return f"SKIPPED {s} {e!r}"
def job_(s):
    k,i=s.split(':')
    f=json.loads(get('https://api.polyhaven.com/files/'+i))
    if k=='m':
        g=f['gltf']['2k']['gltf']; r=B+'m/'+i
        get(g['url'],r+'/model.gltf')
        for rel,x in g['include'].items(): get(x['url'],safe(r,rel))
    elif k=='t':
        for n in f:
            if n in('Diffuse','Rough','nor_gl','AO'): get(f[n]['2k']['jpg']['url'],B+f't/{i}/{n}.jpg')
    elif k=='j': get(f['tonemapped']['url'],B+f'j/{i}.jpg')
    elif k=='h': get(f['hdri'][sys.argv[1]]['hdr']['url'],B+f'h/{i}.hdr')
    return s
with P(8) as p:
    for r in p.map(job,sys.argv[2:]): print(r,end=' ')
