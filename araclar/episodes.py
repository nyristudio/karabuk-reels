# speaker codes: P puslu, T turist, S şoför, K kuzen, H spiker, O öğrenci, A anne, D dayı, E emlakçı
VOICES={'P':'CoeHIrlMg4PqU3j5qSg8','T':'Rnbz9MZgX4nkmTzXgezp','S':'RJsYZtf4IKkIJdJJ1QR4','K':'djCrLiIhRk9t9j1Zxmy4',
 'H':'F1p3klTaskIlYuPtmpaz','O':'bIHbv24MWmeRgasZH58o','A':'NWc9YnQGIYYS3jEBQKN5','D':'R33QX39HljtS2BtCyIMA','E':'WAZGFIhJDtaFOAy9U2D7'}
EPS=[
dict(n=2,slug='servis-saati',title='Servis Saati',tag='Burada saat sorulmaz, vardiya sorulur',bg='road',lines=[
 ('T',"Abi, neden yolda bu kadar servis var?"),
 ('P',"Fark ettin mi? Sen de abi dedin. Karabük seni aldı abi."),
 ('P',"Saat dört, vardiya çıkışı. Bu trafik değil, servis geçit töreni."),
 ('T',"Kaç tane bu servis ya?"),
 ('P',"Saymaya başlarsan, sen bitirmeden öbür vardiya başlar."),
 ('S',"Abi çekilin yoldan, dört yüz kişi eve yetişecek!"),
 ('T',"Peki ben karşıya nasıl geçeceğim?"),
 ('P',"En garantisi bir servise bin abi. Nereye giderse gitsin, sabah yine buraya getirir."),
 ('S',"Binen inmez abi! Yarın sabah yedide vardiyada görüşürüz!"),
 ('P',"Karabük abi! Burada saat sorulmaz, vardiya sorulur. Takip et, servis kaçmasın!")]),
dict(n=3,slug='safranbolu-kuzen',title='Safranbolulu Kuzen',tag='Safranbolu vitrin, Karabük motor',bg='safranbolu',lines=[
 ('K',"Kuzen, bizim Safranbolu UNESCO listesinde. Sizin Karabük ne listesinde?"),
 ('P',"Abi bizim Karabük de liste başı. Duman listesinde."),
 ('K',"Bizim evler üç yüz yıllık, ahşap, tarihi."),
 ('P',"Bizim evde çatal bile çelik abi. Üç yüz yıl sonra da aynı çatalla yersin."),
 ('K',"Ama turistler bize lokum yemeye geliyor."),
 ('P',"Lokumu sizde yerler, çayı bizde içerler abi. Çaydanlık bizde."),
 ('K',"Tamam tamam, haftaya size gelirim."),
 ('P',"Gel abi, ama beyaz gömlekle gelme. Akşama gri olur."),
 ('P',"Karabük abi! Safranbolu vitrin, Karabük motor. Takip et kuzen!")]),
dict(n=4,slug='hava-durumu',title='Hava Durumu',tag='Havası dumanlı, insanı sıcak',bg='tv',lines=[
 ('H',"Ve şimdi hava durumu. İstanbul güneşli, Ankara bulutlu..."),
 ('H',"Karabük ise... parçalı dumanlı."),
 ('P',"Abi o duman değil, bizim bulutlar biraz çalışkan."),
 ('H',"Uyarı: Yarın Karabük'te beyaz çamaşır asmayın."),
 ('P',"Asarsın abi, akşam gri toplarsın. Moda olur."),
 ('H',"Rüzgar, Kardemir yönünden vardiya hızında esecek."),
 ('P',"Bizde tahmin kolay abi. Bacaya bakarsın, duman sağa gidiyorsa rüzgar da sağa."),
 ('H',"Ve Karabük'te sıcaklık: fırın başında bin beş yüz derece."),
 ('P',"Karabük abi! Havası dumanlı, insanı sıcak. Takip et, tahmini kaçırma!")]),
dict(n=5,slug='yabanci-ogrenci',title='Yabancı Öğrenci',tag='Dünyadan gelen abi olarak döner',bg='campus',lines=[
 ('O',"Merhaba! Ben Karabük Üniversitesi'nde okuyorum. Türkçe öğreniyorum."),
 ('P',"Hoş geldin abi! İlk ders: Karabük'te her cümle abi ile başlar."),
 ('O',"Abi... merhaba abi. Nasılsın abi?"),
 ('P',"Aferin abi! Bir haftada Karabüklü olmuşsun."),
 ('O',"Annem telefonda sordu: oğlum orası nasıl? Ben dedim: abi çok güzel."),
 ('P',"Annene de abi dedin yani."),
 ('O',"Evet. Şimdi annem de Karabük'e gelmek istiyor."),
 ('P',"Gelsin abi. İlk gün çay, ikinci gün Kardemir, üçüncü gün o da abi der."),
 ('P',"Karabük abi! Dünyanın her yerinden gelen, abi olarak döner. Takip et!")]),
dict(n=6,slug='annenin-cayi',title='Annenin Çayı',tag='Çayı bitmez, misafiri kaçamaz',bg='salon',lines=[
 ('A',"Hoş geldin kızım, otur, bir çay koyayım."),
 ('T',"Yok teyze, teşekkürler, az önce içtim."),
 ('A',"Az önce içtiysen, şimdi ikinciyi içersin."),
 ('P',"Abi boşuna direnme. Karabük'te çay da vardiyalı, hiç durmaz."),
 ('T',"Ama bu beşinci bardak oldu!"),
 ('A',"Kardemir'in fırını sönüyor mu kızım? Bizim çaydanlık da sönmez."),
 ('P',"Annem çaydanlığı otuz yıldır kapatmadı abi."),
 ('T',"Tamam, son bardak, söz."),
 ('A',"Son bardak deme kızım, uğursuzluk. Bir tane daha koyuyorum."),
 ('P',"Karabük abi! Çayı bitmez, misafiri kaçamaz. Takip et!")]),
dict(n=7,slug='kirilmayan-telefon',title='Kırılmayan Telefon',tag='Telefonu bile vardiyaya hazır',bg='street',lines=[
 ('T',"Eyvah, telefonun düştü!"),
 ('P',"Sakin abi. Kılıfı Kardemir çeliğinden."),
 ('T',"Bir şey olmadı mı?"),
 ('P',"Telefon sağlam abi. Kaldırım biraz üzüldü."),
 ('T',"Bu kılıf kaç kilo ya?"),
 ('P',"Üç kilo abi. Hem telefon hem dambıl. Spor salonuna gerek yok."),
 ('T',"Peki cebin yırtılmıyor mu?"),
 ('P',"Cebim de çelik abi. Annem dikti, kaynakla."),
 ('P',"Karabük abi! Telefonu bile vardiyaya hazır. Takip et!")]),
dict(n=8,slug='gurbetci-dayi',title='Gurbetçi Dayı',tag='Gurbetçinin parfümü burada',bg='street',lines=[
 ('D',"Yeğenim, Almanya'da otuz yıl fabrikada çalıştım."),
 ('P',"Hoş geldin dayı! Nasıl oradaki fabrikalar?"),
 ('D',"Temiz, düzenli, sessiz... Ama bir şey eksik."),
 ('P',"Ne eksik dayı?"),
 ('D',"Duman kokusu yok yeğenim! Otuz yıl rahat uyuyamadım."),
 ('P',"Gel dayı, burada derin bir nefes al."),
 ('D',"Oh be! Burnum memlekete döndü!"),
 ('P',"Dönerken sana bir kavanoz Karabük havası koyayım mı abi?"),
 ('D',"Koy yeğenim, iki kavanoz koy. Biri komşuya hediye."),
 ('P',"Karabük abi! Gurbetçinin parfümü burada. Takip et!")]),
dict(n=9,slug='karabuk-yokuslari',title='Karabük Yokuşları',tag='Yokuşu dik, insanı dik',bg='hill',lines=[
 ('T',"Bu yokuş ne kadar dik böyle!"),
 ('P',"Abi Karabük'te düz yol arayan, Kardemir'de tatil arar."),
 ('T',"Kar da yağıyor, nasıl çıkacağız?"),
 ('P',"Kolay abi. Yukarı çıkarken spor, aşağı inerken kızak."),
 ('T',"Kızak nerede?"),
 ('P',"Annemin tepsisi abi. Çelik, üç vites."),
 ('T',"Ya düşersek?"),
 ('P',"Düşsek de dert değil abi. Yokuş bizi aşağıda servis durağına bırakır."),
 ('P',"Karabük abi! Yokuşu dik, insanı dik. Takip et!")]),
dict(n=10,slug='kiralik-ev',title='Kiralık Ev',tag='Her pencereden çelik manzara',bg='flat',lines=[
 ('E',"Buyurun, ev arıyormuşsunuz. Çok güzel bir dairemiz var."),
 ('T',"Manzarası nasıl?"),
 ('E',"Muhteşem! Salondan Kardemir, mutfaktan Kardemir, banyodan... yine Kardemir."),
 ('T',"Başka manzara yok mu?"),
 ('P',"Abi Karabük'te deniz manzarası sorulmaz, baca manzarası sorulur."),
 ('E',"Balkonu da geniş. Ama her gün silmek lazım."),
 ('P',"Sabah silersin abi, akşam yine gri. Karabük'ün spor salonu."),
 ('T',"Peki kirası?"),
 ('E',"Kira uygun. Manzara bedava, duman hediye!"),
 ('P',"Karabük abi! Her pencereden çelik manzara. Takip et!")]),
dict(n=11,slug='kardemir-isiklari',title='Kardemir Işıkları',tag='Romantizmi bile çelik',bg='night',lines=[
 ('T',"Burası çok romantikmiş. Şu ışıklar ne?"),
 ('P',"Abi onlar yıldız değil, Kardemir. Gece vardiyası."),
 ('T',"Yine mi Kardemir?"),
 ('P',"Abi Karabük'te gün batımı bile fırından çıkar."),
 ('T',"Bari bir dilek tutayım. Kayan yıldız var mı?"),
 ('P',"Kayan yıldız yok abi, ama akan cüruf var. Dilek için o da olur."),
 ('T',"Ne diledin peki?"),
 ('P',"Servisler yarın sabah zamanında gelsin abi."),
 ('P',"Karabük abi! Romantizmi bile çelik. Takip et!")]),
]
BR=' <break time="2.0s" /> '
def prompts():
    out=[]
    for e in EPS:
        sp=[]
        for s,_ in e['lines']:
            if s not in sp: sp.append(s)
        for s in sp:
            out.append((e['n'],s,BR.join(t for ss,t in e['lines'] if ss==s)))
    return out
if __name__=='__main__':
    import json
    p=prompts(); tot=sum(len(x[2]) for x in p)
    print(len(p),'calls',tot,'chars')
    json.dump([dict(n=a,s=b,voice=VOICES[b],text=c) for a,b,c in p],open('prompts.json','w'),ensure_ascii=False,indent=0)
