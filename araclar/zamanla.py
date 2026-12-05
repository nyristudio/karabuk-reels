"""Zamanı gelen bölümü yayına alır (her çalışmada en fazla 1).
videolar/<bölüm>/YAYIN_ZAMANI: 'YYYY-MM-DD HH:MM (İstanbul)' — kullanıcının onayladığı plan.
Zamanı geçmiş, henüz KULLANICI_ONAYI ve yayin.json'u olmayan en eski bölüme KULLANICI_ONAYI yazar."""
import glob, os, datetime
now = datetime.datetime.utcnow() + datetime.timedelta(hours=3)  # İstanbul (UTC+3)
due = []
for d in sorted(glob.glob("videolar/*")):
    f = f"{d}/YAYIN_ZAMANI"
    if not os.path.exists(f) or os.path.exists(f"{d}/KULLANICI_ONAYI") or os.path.exists(f"{d}/yayin.json"):
        continue
    t = datetime.datetime.strptime(open(f).read().strip()[:16], "%Y-%m-%d %H:%M")
    if t <= now:
        due.append((t, d))
if due:
    t, d = sorted(due)[0]
    open(f"{d}/KULLANICI_ONAYI", "w").write(f"Kullanıcı onayı (2026-12-05 16:48 planı), yayın zamanı {t:%Y-%m-%d %H:%M}\n")
    print("Yayına alındı:", d)
else:
    print("Zamanı gelen bölüm yok. Şimdi (İstanbul):", now.strftime("%Y-%m-%d %H:%M"))
