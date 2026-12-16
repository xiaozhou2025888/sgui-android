#!/usr/bin/env python3
import base64,io,os,re,tarfile,urllib.request as U,zlib
S=U.urlopen(U.Request('https://sgui-src-data.app.workbuddy.host/?sharecode=KCLKMJLJHC',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf-8','ignore')
B=re.search(r'id="d">([A-Za-z0-9+/=]+)',S).group(1)
T=tarfile.open(fileobj=io.BytesIO(zlib.decompress(base64.b64decode(B))))
T.extractall('.')
os.chmod('gradlew',0o755)
p='app/src/main/assets/www/mobile.css'
open(p,'ab').write(zlib.decompress(base64.b64decode('eNqVVdtu4zYQffdX6GWx9jY0LNebphRQ9FcocSTNhiIFkvIlQv69Q1KW5SQusC+6cebwzOGZ0b8dSBTZuhNndkLpW/582PXnzbji1hg/MtYrcQHLWp7n+/78vmp9p55KIy9jis93u2/FLZ1ej6fCHMHWypzYmbcoJej3VUyR6AIebyzKIlyYh46+eGCVUUOnHe9QE9p695TXdvMhxpqT42LwJosXisiOwq5vJDdpn39+jAQzMdp9ZPe+2namRAXMG6PcWCugdSt6Hi4zd35Eh6WCoqGV51D6tgsJYwvYtJ7/SXIUvZASdcN3WU6yFbXRnjl8A1Jr+zPmODPYCkphxwkne6HAeZOrPNuqxf53uMT4LN4eMcrvGcXj2ypTCcVKr++yPoU5Y30kMnbCNiSmgtqTloHA4T4ic6Cg8jNeEGIh+f6hMJQv0U4+imkLCIqw4AblXaJxr3SW//VzIePCZ9uyYUd8G98YaglnojyBThm9qNBfeF50eGYkqZasMxK4NrYTarFrC0LOhtVGQ1gzp7E3Dj0azS2QKfEIBToTnuhTeoKPx1uUonptrBm05N4K7XphQfsEyHkJtbEwVqQRfeXfvxfzHqIkxIEQUTsI+pfGSnK6FRIHx1G3YNEv8VNDoH5l+81c7fb5mTCR8C2DI23iYkXFVSSWJy7bUCypPH5NmHY/M9cKSaxvilyT5kI+sQkBrGwWfF72IZcJss3NKi/BAsFgySBxOSsH742+muSwMMlhivLoFYyfOyoNhfkIQ2sVsb/IdOTXIG8aOsWvwXmsL+x6AhUEpa5en1sqNG9oj4w6qFqHtz8y0Me1EzUwEkiweEqsNES522yK5RD6zE/3rAMv7uboIiHsnqdGoEgPZx+nQ3TuHJUWqwA+4Rz2N4kO+2u6ulisQtc/xTeaAR4eaxogowT/Kx4dfSEUNpohTWi3VC2MuK/LIvRkKOr+NO1ca8mtU8GJsI/z6SG9uByP93HNDuD1C70mVuH3sZilHjsYFyMqTrA5af8Sg6RitShHm4ZJCEnnzKMbPvyHyBmUtSm+5nfrg7+pD95X/wFznbzw')))
print('restored',len(T.getnames()),'files')
# rebuild 2026-12-16
