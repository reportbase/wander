# list or extract members of a remote zip by HTTP range requests (no full download)
import sys, io, zipfile, urllib.request, ssl
class RangeFile(io.RawIOBase):
    def __init__(s, url):
        s.url=url; s.pos=0
        r=urllib.request.urlopen(urllib.request.Request(url, method='HEAD'))
        s.size=int(r.headers['Content-Length'])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s, off, wh=0):
        s.pos = off if wh==0 else s.pos+off if wh==1 else s.size+off
        return s.pos
    def read(s, n=-1):
        if n<0: n=s.size-s.pos
        if n==0 or s.pos>=s.size: return b''
        end=min(s.pos+n, s.size)-1
        req=urllib.request.Request(s.url, headers={'Range':f'bytes={s.pos}-{end}'})
        d=urllib.request.urlopen(req).read(); s.pos+=len(d); return d
    def readinto(s,b):
        d=s.read(len(b)); b[:len(d)]=d; return len(d)
url=sys.argv[1]
z=zipfile.ZipFile(io.BufferedReader(RangeFile(url), buffer_size=1<<20))
if len(sys.argv)==2:
    for i in z.infolist():
        if not i.filename.endswith(('.png','.jpg')): print(i.file_size, i.filename)
else:
    out=sys.argv[3]
    for name in sys.argv[2].split(','):
        with open(f"{out}/{name.split('/')[-1]}",'wb') as f: f.write(z.read(name))
        print('got', name)
