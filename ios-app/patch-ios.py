#!/usr/bin/env python3
"""`npx cap add ios` sonrasi calisir: izinler, surum, simge, acilis ekrani, yazdirma eklentisi.
Beklenen yer bulunamazsa HATA verir (sessizce gecmez)."""
import glob, json, os, plistlib, re, sys
from PIL import Image

root = os.path.dirname(os.path.abspath(__file__))
app = os.path.join(root, 'ios', 'App', 'App')
run_no = os.environ.get('RUN_NUMBER', '1')
APP_ID = 'com.mndijital.online'
BG = (238, 242, 245)

def must(cond, msg):
    if not cond:
        print('HATA:', msg); sys.exit(1)

cfg = json.load(open(os.path.join(root, 'capacitor.config.json'), encoding='utf-8'))
must(cfg.get('appId') == APP_ID, 'appId yanlis')
host = cfg['server']['url'].split('//')[1].strip('/')

# 1) Info.plist: izin metinleri, yerel ag (dukkandaki PC), internetsiz calisma (app-bound), yedeklerin Dosyalar'da gorunmesi
p = os.path.join(app, 'Info.plist'); must(os.path.exists(p), 'Info.plist yok')
info = plistlib.load(open(p, 'rb'))
info['CFBundleDisplayName'] = 'MNDİJİTAL'
info['NSCameraUsageDescription'] = 'Barkod ve fatura karekodu okutmak için kamera kullanılır.'
info['NSLocalNetworkUsageDescription'] = 'Dükkândaki bilgisayarla Wi-Fi üzerinden eşitlemek için yerel ağ kullanılır.'
info['NSPhotoLibraryAddUsageDescription'] = 'Paylaşılan fiş ve döküm resimlerini kaydetmek için kullanılır.'
info['NSAppTransportSecurity'] = {'NSAllowsLocalNetworking': True}
info['WKAppBoundDomains'] = [host]
info['UIFileSharingEnabled'] = True
info['LSSupportsOpeningDocumentsInPlace'] = True
plistlib.dump(info, open(p, 'wb'))

# 2) surum
p = os.path.join(root, 'ios', 'App', 'App.xcodeproj', 'project.pbxproj'); s = open(p, encoding='utf-8').read()
s, n = re.subn(r'CURRENT_PROJECT_VERSION = [^;]+;', f'CURRENT_PROJECT_VERSION = {run_no};', s); must(n > 0, 'CURRENT_PROJECT_VERSION yok')
must(APP_ID in s, 'proje paket kimligi yanlis')
open(p, 'w', encoding='utf-8').write(s)

# 3) simge (App Store saydam simge kabul etmez) ve acilis ekrani
src = Image.open(os.path.join(root, '..', 'build', 'icon-master.png')).convert('RGBA')
def flat(size, inner, bg):
    out = Image.new('RGB', (size, size), bg)
    r = src.resize((inner, inner), Image.LANCZOS)
    out.paste(r, ((size - inner) // 2, (size - inner) // 2), r)
    return out
icons = glob.glob(os.path.join(app, 'Assets.xcassets', 'AppIcon.appiconset', '*.png'))
must(icons, 'AppIcon bulunamadi')
for f in icons:
    w = Image.open(f).size[0]
    flat(w, w, src.getpixel((src.size[0] // 2, 8))[:3]).save(f)
splash = glob.glob(os.path.join(app, 'Assets.xcassets', 'Splash.imageset', '*.png'))
must(splash, 'Splash bulunamadi')
for f in splash:
    w = Image.open(f).size[0]
    flat(w, w // 6, BG).save(f)

# 4) yazdirma eklentisi: AppDelegate.swift'e eklenir (projeye ayri dosya tanitmak gerekmez) ve eklenti listesine yazilir
p = os.path.join(app, 'AppDelegate.swift'); s = open(p, encoding='utf-8').read()
must('import Capacitor' in s, 'AppDelegate beklenen bicimde degil')
if 'YazdirPlugin' not in s:
    s += open(os.path.join(root, 'native', 'YazdirPlugin.swift'), encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(s)
p = os.path.join(app, 'capacitor.config.json'); must(os.path.exists(p), 'uretilen capacitor.config.json yok (once cap sync)')
c = json.load(open(p, encoding='utf-8'))
must(isinstance(c.get('packageClassList'), list), 'packageClassList yok')
if 'YazdirPlugin' not in c['packageClassList']:
    c['packageClassList'].append('YazdirPlugin')
json.dump(c, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

print('Yama tamam (iPhone): derleme', run_no, '·', APP_ID, '·', host)
