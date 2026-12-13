# @dumanlikent.ai Reels hattı — "100.000 Çakal vs 1 Minik Kedi"

Bu depo **@dumanlikent.ai** Instagram hesabının Reels hattıdır. 13 Aralık 2026'dan itibaren hesapta
**kedi–çakal serisi** paylaşılır. Eski Karabük serisi ("Dumanlı Kentin Puslu Çocuğu") depodan kaldırıldı;
geçmişi git kayıtlarında duruyor. @cizgikesitai hesabıyla karıştırma; oraya asla paylaşım yapılmaz
(`araclar/instagram_yukle.py` içinde kilit var).

## Seri
Düşük poligonlu 3D sahne (three.js, `uretim/kedi-cakal/`): ufka kadar çakal ordusu, kırmızı atkılı turuncu yavru kedi,
evi ve 48 saatlik geri sayım. İzleyiciden etkileşim istenir: beğeni +1 kedi, yorum +1, arkadaşına gönder +4,
takip +10; her bölümün sonunda "planını yoruma yaz", en çok beğenilen yorum bir sonraki bölümün konusu olur.
- Bölüm 1: kurulum (ordu, kedi, kurallar, iki seçenek: ağaç baskını / dev yumak tuzağı).
- Sonraki bölümler, önceki bölümün en çok beğenilen yorumundaki planı anlatır.
- Videoda sahte kullanıcı adı ya da sahte beğeni sayısıyla gerçekmiş gibi yorum gösterme; örnek yorum açıkça "Örnek yorum" diye yazılır.

## Değişmez kurallar (kullanıcı isteği)
- **Kullanıcı onayı olmadan hiçbir şey yayınlanmaz.** Bölüm üret → kullanıcıya gönder → onay bekle.
  Onay gelirse klasöre `YAYIN_ZAMANI` (`YYYY-MM-DD HH:MM (İstanbul)`) ya da hemen yayın için `KULLANICI_ONAYI` ekle.
- Paylaşım: `.github/workflows/yayinla.yml`, workflow_dispatch ile tetiklenir; `araclar/zamanla.py` zamanı gelen
  bölüme `KULLANICI_ONAYI` yazar, `araclar/instagram_yukle.py` yükler. GitHub'ın kendi zamanlayıcısı güvenilmez;
  düzenli yayın gerekiyorsa Claude zamanlanmış görevi tetikler (şu an kapalı).
- Fon müziği sakin/gergin alçak bir bant; zıplayan, tekrarlı sentez döngü kullanılmaz.
- Sesler ElevenLabs (`account_get_usage` ile kalan karakteri kontrol et), model `eleven_multilingual_v2`.

## Üretim (uretim/kedi-cakal/)
- `scene.html`: sahne, kamera planları (`shotAt`), alt yazı ve ekran yazıları. Plan geçişleri anlatıcının kelime zamanlarına bağlı (`words.json`).
- `node render.js test <saniyeler>` ile kare kontrolü; `node render.js full <süre> <i0> <i1> <adım> x <port>` kareleri `frames/`'e yazar
  (kaldığı yerden devam eder; iki işçi: adım 2, i0 0 ve 1). Sonra `ffmpeg -framerate 30 -i frames/f%05d.jpg -i mix.m4a ...`.
- `mix.py`: anlatıcı + müzik + efektler → `mix.m4a`. Tarayıcı: Playwright Chromium, `--use-angle=swiftshader`.
- Paketleme: `videolar/NNN-ad/` altına `video.mp4`, `kapak.jpg`, `aciklama.txt` (ilk satır kanca ≤125 karakter, yorum sorusu,
  3–5 konu etiketi), `senaryo.md`; `python3 araclar/aciklama_kontrol.py videolar/NNN-ad` → HAZIR.

## Gizli anahtarlar
`IG_ACCESS_TOKEN` (dumanlikent.ai, işletme girişi anahtarı) depo Secrets'ta. Hesap kimliği 17841427421688330 kodda.
