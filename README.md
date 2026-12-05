# Dumanlı Kentin Puslu Çocuğu 🏭

Karabük temalı, ElevenLabs sesli komik çizgi Reels serisi.

Her bölüm `videolar/<no>-<ad>/` altında: `video.mp4`, `kapak.jpg`, `aciklama.txt`, `senaryo.md`.

## Yayın
Bölüm klasörüne `KULLANICI_ONAYI` dosyası eklenip `main`'e itilince
`.github/workflows/yayinla.yml` bölümü Instagram'a Reels olarak yükler ve linki `yayin.json`'a yazar.
Onay dosyası olmayan bölüm asla yayınlanmaz.

Gizli anahtarlar (Settings → Secrets and variables → Actions):
- `IG_ACCESS_TOKEN` — Karabük hesabının erişim anahtarı
- `IG_USER_ID` — Karabük Instagram hesabının kimlik numarası
