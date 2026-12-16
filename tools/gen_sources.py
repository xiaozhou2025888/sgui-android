#!/usr/bin/env python3
import base64,io,os,re,tarfile,urllib.request as U,zlib
S=U.urlopen(U.Request('https://sgui-src-data.app.workbuddy.host/?sharecode=KCLKMJLJHC',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf-8','ignore')
B=re.search(r'id="d">([A-Za-z0-9+/=]+)',S).group(1)
T=tarfile.open(fileobj=io.BytesIO(zlib.decompress(base64.b64decode(B))))
T.extractall('.')
os.chmod('gradlew',0o755)
print('restored',len(T.getnames()),'files')
