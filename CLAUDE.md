# Karabük Reels hattı — "Dumanlı Kentin Puslu Çocuğu"

Bu depo **@dumanlikent.ai** Instagram hesabının Reels hattıdır (Karabük temalı, çizgi, komik).
@cizgikesitai hesabıyla (karikatur-reels deposu) karıştırma; oraya asla paylaşım yapılmaz
(`araclar/instagram_yukle.py` içinde kilit var).

## Değişmez kurallar (kullanıcı isteği)
- **Kullanıcı onayı olmadan hiçbir şey yayınlanmaz.** Yeni bölüm üret → kullanıcıya gönder → onay bekle.
  Onay gelirse klasöre `YAYIN_ZAMANI` (`YYYY-MM-DD HH:MM (İstanbul)`) yaz ve push et.
- Yayın saatleri: her gün **12:00, 14:00, 16:00, 18:00** (İstanbul), günde 4 video.
  GitHub'ın kendi zamanlayıcısı güvenilmez çıktı (6 Aralık 12:00 kaçtı); bunun yerine Claude zamanlanmış görevi her yuvada
  `yayinla.yml`'i workflow_dispatch ile tetikler, o da `araclar/zamanla.py` ile zamanı gelen bölüme
  `KULLANICI_ONAYI` yazar ve yükler. Yeni onaylı bölümleri, son planlı yuvadan sonraki boş yuvalara sırayla koy.
- **Elde yayınlanmamış video varken yeni video hazırlama** (kullanıcı isteği, 2026-12-05).
- **"Abi" yerine "abisinin":** yeni videolarda Puslu Çocuk "abi" demez, onun yerine Karabük ağzıyla
  "abisinin" der (ör. "Abisinin, burası Karabük!"). Bunu da abartma: bölüm başına 2–3 kez yeter.
  (Kullanıcı isteği, 2026-12-05. Önceki 11 bölüm olduğu gibi kalır, müzikleri de değişmez.)
- **Fon müziği değişti:** eski zıplayan sentez döngü kullanılmaz (sinir bozucu bulundu).
  `araclar/mix_ep.py` artık sakin akor + seyrek tını kullanıyor; daha da sade tutabilirsin, yüksek/tekrarlı tını yok.
- Süre hedefi 45 sn – 1 dk. Dikey 1080x1920, 30 fps.
- Sesler ElevenLabs (ücretsiz hesap, ayda 10.000 karakter; `account_get_usage` ile kontrol et).
  Model: `eleven_multilingual_v2`. Konuşmacı başına tek çağrı, replikler arasına `<break time="2.0s" />`;
  dönen kelime zamanlarındaki break işaretlerinden replikler ayrılır (`araclar/prep_ep.py`).
- Kişilere, gerçek kurumlara hakaret yok; Kardemir logosu/kurumsal görseli kullanılmaz, yalnızca adı geçer.

## Senaryo ve açıklama kuralları (instagram-agent-skill'den uyarlandı, 2026-12-11)
- **Kanca ilk 2 saniyede:** ilk replik ~6 kelime, selam/"bugün size" yok; somut bir sayı ya da absürt sonuçla aç
  ("Kardemir'in dumanı 3 mahalle öteden kahvaltımı yaktı" gibi). Bölüm, normalde 6. saniyede gelecek cümleyle başlar.
- **Ekrandaki kanca yazısı** ilk karede, en fazla 6 kelime, konuşulan cümlenin kısa/sert hâli. Güvenli alan: 1080x1920'de
  y 230–1440 arası, sağdaki 230 px boş (Reels arayüzü üstüne biner).
- **Bir bölüm = bir fikir.** İki ayrı şaka konusu varsa iki bölümdür (şakaları bölümlere yayma kuralıyla aynı).
- **Görüntü her ~4 saniyede değişsin** (yakın plan, fx, karakter girişi); sabit kare izleyicinin çıktığı yerdir.
- **Döngü:** son replik ilk replikteki bir kelimeyi tekrarlasın; video bitince baştan izlenmesi kolaylaşır.
- **Tek çağrı:** sonda tek istek (yorum sorusu). "Takip et, beğen, kaydet" hepsi birden olmaz.
- **aciklama.txt:** ilk satır kanca (≤125 karakter), sonra bölüm adı, kişisel ve tek kelimeyle cevaplanan yorum sorusu
  ("Senin pencereden ne görünüyor? 👇" gibi), en sonda **3–5 konu etiketi** (`#Karabük` dahil; #reels/#komikvideo gibi
  genel etiket yok; Instagram 18.12.2025'ten beri 5'ten fazlasını saymıyor). Paketlerken
  `python3 araclar/aciklama_kontrol.py videolar/NNN-ad` → HAZIR ya da BAK olmalı. Yükleyici de son güvence olarak fazla
  etiketi, görünmez karakterleri ve em dash'i Instagram'a göndermeden temizler.

## Karakterler ve sesler (voice_id)
P Puslu Çocuk — Kirpi `CoeHIrlMg4PqU3j5qSg8` · T Turist — Duygu C `Rnbz9MZgX4nkmTzXgezp`
S Servis şoförü `RJsYZtf4IKkIJdJJ1QR4` · K Safranbolulu kuzen `djCrLiIhRk9t9j1Zxmy4` · H Spiker `F1p3klTaskIlYuPtmpaz`
O Yabancı öğrenci `bIHbv24MWmeRgasZH58o` · A Anne `NWc9YnQGIYYS3jEBQKN5` · D Gurbetçi dayı `R33QX39HljtS2BtCyIMA`
E Emlakçı `WAZGFIhJDtaFOAy9U2D7`

## Üretim hattı (araclar/)
1. `episodes.py` — senaryo (konuşmacı, replik), `staging.py` — sahnedeki karakterler ve görsel şakalar (fx).
2. ElevenLabs ile sesleri üret; mp3'leri `raw/NN_<S>.mp3`, kelime zamanlarını `raw/words.json`'a koy.
3. `python3 prep_ep.py N` → `epNN/data.json`; `python3 mix_ep.py epNN` → `epNN/mix.m4a`.
4. Önce `node render_ep.js epNN test <saniyeler>` ile kareleri kontrol et, sonra `node render_ep.js epNN full`
   ve sesle birleştir (`ffmpeg -i video_tmp.mp4 -i mix.m4a -map 0:v -map 1:a -c copy`).
5. `videolar/NNN-<ad>/` altına `video.mp4`, `kapak.jpg`, `aciklama.txt`, `senaryo.md`. Kullanıcıya gönder, onay bekle.
Arka planlar (engine.html `BG`): street, road, safranbolu, tv, campus, salon, hill, flat, night.

## Gizli anahtarlar
`IG_ACCESS_TOKEN` (dumanlikent.ai, işletme girişi anahtarı) depo Secrets'ta. Hesap kimliği 17841427421688330 kodda.
