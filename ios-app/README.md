# iPhone uygulaması (TestFlight) — gerçek derleme ve gerçek iPhone'da DENENMEDİ

Android `apk/` klasöründen ayrıdır. Uygulama https://mnd.byangelstudyo.com adresinden yüklenir.
Derleme: GitHub Actions "iPhone TestFlight (Online)" (elle ya da `ios-deneme` dalına push).

## Bir kez yapılacaklar (Mehmet; anahtarlar sohbete/dosyaya yazılmaz)
1. developer.apple.com → Certificates, Identifiers & Profiles → Identifiers → + → App IDs → App
   Description: MNDIJITAL Online · Bundle ID (Explicit): `com.mndijital.online`
2. appstoreconnect.apple.com → Uygulamalarım → + → Yeni Uygulama: iOS, ad "MNDİJİTAL Online",
   dil Türkçe, paket kimliği `com.mndijital.online`, SKU `mndijital-online`.
3. App Store Connect → Users and Access → Integrations → App Store Connect API → + (rol: **Admin**).
   `.p8` dosyasını indir (yalnız bir kez indirilir). Key ID ve Issuer ID'yi not al.
4. developer.apple.com → Membership → Team ID.
5. GitHub deposu → Settings → Secrets and variables → Actions → New repository secret:
   `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8` (p8 dosyasının tüm metni).

## iPhone'da olmayanlar
Bluetooth fiş yazıcısı ve Drive klasörüne otomatik yedek (ekranda gizli). Yedekler Dosyalar → iPhone'umda → MNDİJİTAL altında.
