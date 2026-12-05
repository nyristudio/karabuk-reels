# per-episode staging: default cast, per-line cast overrides, fx (line idx, at keyword or seconds)
L=lambda i,at,typ,text,**k: dict(line=i,at=at,type=typ,text=text,**k)
ST={
2:dict(cast=['P','T'],over={5:['P','S','T'],8:['P','S','T']},fx=[
  L(1,'abi','burst','ABİ DEDİ!',color='#ff4d2e',x=760,y=640),
  L(1,'aldı','sticker','#KarabükSeniAldı',y=480),
  L(2,'geçit','label','SERVİS GEÇİT TÖRENİ',color='#ff7a2f'),
  L(4,'vardiya','label','YENİ VARDİYA BAŞLADI',color='#8134af'),
  L(5,0.0,'burst','DÜÜT DÜÜT!',color='#ffd21f',x=540,y=620),
  L(7,'buraya','label','GERİ DÖNÜŞ GARANTİLİ',color='#2e9e5b'),
  L(8,'yedide','label','07:00 VARDİYA',color='#1f5fbf')]),
3:dict(cast=['P','K'],fx=[
  L(0,'UNESCO','label','UNESCO ✔',color='#2e9e5b',y=480),
  L(1,'Duman','label','DUMAN LİSTESİ: 1. SIRA',color='#d63b2f'),
  L(2,'üç','label','300 YAŞINDA',color='#6b4a32'),
  L(3,'çatal','burst','ÇELİK ÇATAL!',color='#c9d1d9',x=540,y=600),
  L(5,'Çaydanlık','label','ÇAYDANLIK BİZDE',color='#b5341c'),
  L(7,'gri','label','BEYAZ ➜ GRİ',color='#6b6b6b')]),
4:dict(cast=['H','P'],fx=[
  L(0,'İstanbul','icon','sun',x=330,y=600,keep=True),
  L(0,'Ankara','icon','cloud',x=560,y=650,keep=True),
  L(1,'dumanlı','icon','smoke',x=760,y=560,keep=True),
  L(1,'dumanlı','burst','PARÇALI DUMANLI',color='#ffd21f',x=540,y=420,dur=2.2,size=90),
  L(3,'beyaz','icon','shirt',x=880,y=760,keep=True),
  L(5,'Kardemir','icon','wind',x=680,y=760,keep=True),
  L(7,'derece','burst','1500°C',color='#ff4d2e',x=540,y=440,size=130,dur=2.5),
  L(7,'derece','icon','therm',x=220,y=560,keep=True)]),
5:dict(cast=['P','O'],fx=[
  L(0,'Türkçe','label','TÜRKÇE SEVİYESİ: 0',color='#3aa0d8'),
  L(2,0.2,'burst','ABİ x3!',color='#ffd21f',x=760,y=600),
  L(3,'Karabüklü','label','KARABÜKLÜ SERTİFİKASI ✔',color='#2e9e5b'),
  L(5,'abi','burst','ANNESİNE BİLE ABİ!',color='#ff4d2e',x=540,y=600,size=84),
  L(7,'çay','label','1. GÜN: ÇAY',color='#b5341c',dur=1.0),
  L(7,'Kardemir','label','2. GÜN: KARDEMİR',color='#6b5550',dur=1.0),
  L(7,'üçüncü','label','3. GÜN: ABİ',color='#ff7a2f',dur=1.6)]),
6:dict(cast=['A','T','P'],fx=[
  L(4,'beşinci','burst','5. BARDAK!',color='#ffd21f',x=540,y=600),
  L(6,'otuz','label','ÇAYDANLIK: 30 YILDIR AÇIK',color='#b5341c'),
  L(8,'daha','burst','+1 ÇAY',color='#2e9e5b',x=540,y=620)]),
7:dict(cast=['P','T'],opt={0:{'T':{'shock':1}}},fx=[
  L(0,'düştü','phone','',x=560,y=1330,y0=820,until_line=4),
  L(1,'Kardemir','label','KILIF: %100 ÇELİK',color='#6b5550'),
  L(3,'Kaldırım','burst','KRAK!',color='#ff4d2e',x=560,y=1180),
  L(5,'Üç','label','3 KİLO = DAMBIL',color='#1f5fbf'),
  L(7,'kaynakla','burst','KAYNAKLI CEP!',color='#ff7a2f',x=540,y=600)],
  flex={5:'P'}),
8:dict(cast=['P','D'],fx=[
  L(0,'otuz','label','ALMANYA: 30 YIL',color='#5b4a3a'),
  L(4,'Duman','burst','DUMAN ÖZLEMİ!',color='#c9d1d9',x=540,y=600),
  L(5,'nefes','label','DERİN NEFES...',color='#6b5550'),
  L(6,'Oh','burst','OH BE!',color='#ffd21f',x=760,y=620,size=130),
  L(7,'kavanoz','icon','jar',x=540,y=560,keep=True),
  L(8,'iki','label','x2 KAVANOZ',color='#d63b2f',y=760)]),
9:dict(cast=['P','T'],fx=[
  L(0,'dik','label','EĞİM: ÇOK',color='#d63b2f',y=800),
  L(3,'kızak','label','İNİŞ = KIZAK',color='#1f5fbf',y=800),
  L(5,'tepsisi','icon','tray',x=540,y=620,keep=True,until_line=8),
  L(7,'servis','label','SERVİS DURAĞI',color='#ff7a2f',y=800)]),
10:dict(cast=['E','T','P'],fx=[
  L(2,'Salondan','label','SALON: KARDEMİR',color='#6b5550',dur=1.0,y=960),
  L(2,'mutfaktan','label','MUTFAK: KARDEMİR',color='#8a6e62',dur=1.0,y=960),
  L(2,'yine','label','BANYO: YİNE KARDEMİR',color='#d63b2f',dur=2.0,y=960),
  L(4,'baca','sticker','#BacaManzaralı',y=560),
  L(6,'gri','label','BALKON: GRİ',color='#6b6b6b',y=960),
  L(8,'hediye','burst','DUMAN HEDİYE!',color='#ffd21f',x=540,y=600)]),
11:dict(cast=['P','T'],fx=[
  L(1,'Gece','label','GECE VARDİYASI',color='#8134af'),
  L(3,'fırından','burst','GÜN BATIMI: FIRINDAN',color='#ff7a2f',x=540,y=600,size=80),
  L(5,'cüruf','label','AKAN CÜRUF = DİLEK ✔',color='#ff4d2e'),
  L(7,'Servisler','burst','EN ROMANTİK DİLEK!',color='#ffd21f',x=540,y=600,size=84)]),
}
