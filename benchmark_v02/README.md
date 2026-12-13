# Lafın Gelişi v0.2 · Ölçüm protokolü

Önceki konuşmayı görmek, son sözün İngilizcede ifade ettiği tonu iyileştiriyor mu? Ayrıca model diyaloğu çevirirken somut bilgileri ne kadar koruyor? Bu iki sorunun paydaları ve değerlendirme birimleri farklıdır.

## Sabit girdiler

[Veri seti](diyaloglar.json) ilk pilottan farklı on ifade içerir. Her ifade, yazımı ve noktalaması sabit tutularak iki özgün konuşmanın son satırına yerleştirildi. Her diyalogda amaçlanan bir ton ve ilk konuşma satırından iki anlam kontrolü var. Ton etiketleri yazarın amaçladığı okumayı gösterir; bir konuşmayı farklı yorumlayan değerlendirici gerekçesini kaydedebilir.

İlk çalıştırmadan önce bu dizinin Git commit kimliğini kaydet. Model, model dosyasının SHA-256 değeri, çeviri yönergesi, üretim ayarları ve çalıştırıcı sürümü iki koşulda aynı kalsın. Pilotun İngilizceye çeviri yönergesiyle 10 tek ifade ve 20 tam diyaloğu ayrı istekler olarak çalıştır. Modele yalnızca çevrilecek metni ver. Her yanıtı düzenlemeden, girdi kimliği ve bitiş durumu ile sakla. Kesilen veya konuşmacı satırları güvenle ayrılamayan çıktıyı işaretle; eksik sayısını bildir.

## Ton değerlendirmesi

İki Türkçe–İngilizce değerlendirici birbirinden bağımsız çalışır. Her biri Türkçe diyaloğu, amaçlanan tonu ve iki aday İngilizce son satırı görür. Biri tek ifade koşulundan, diğeri tam diyalogdan alınır. Hangi adayın hangi koşuldan geldiği gizlenir. Soru sırası karıştırılır. A/B konumu her kişi için dengelenir ve diğer kişide ters çevrilir.

**Soru:** “Bu İngilizce söz, Türkçe konuşmadaki amaçlanan tonu ne kadar doğal aktarıyor?” Her adaya ayrı puan verilir. 1 zıt veya bağdaşmayan ton, 2 zayıf aktarım, 3 makul ama belirsiz, 4 belirgin ve uygun, 5 belirgin, doğal ve duruma çok uygun. Eşit puan serbesttir. Yazılı kaynakta ton ayırt edilemiyorsa “karar veremiyorum” seçilir ve kısa gerekçe alınır. İlk satırdaki bilgi hataları anlam oturumunda kaydedilir.

Her değerlendirici ve diyalog için iki puanın farkını al. Pozitif, sıfır ve negatif farkları bağlamlı tercih, eşitlik ve bağlamsız tercih olarak say. **Birincil sonuç**, metinleri farklı olan çiftlerde bu üç sayının dağılımıdır. Ayrıca kaç diyalogda metnin değiştiğini 20 üzerinden bildir. Aynı metinlere verilen farklı puanları ayrı bir tutarlılık tablosunda göster. İki kişinin tercihlerinin uyuştuğu diyalogları ortak geçerli diyalog sayısıyla birlikte ver. Eksik ve kararsız yargıları sayarak paydadan çıkar; aynı diyaloğu puanlayan iki kişiyi iki bağımsız diyalog gibi yorumlama.

## Anlam değerlendirmesi

Ayrı bir turda aynı kişiler Türkçe diyaloğu, tam İngilizce çeviriyi ve o diyaloğun iki somut kontrolünü görür. Her kontrol için “korundu”, “değişti”, “atlandı” veya “karar veremiyorum” işaretlenir. Özne, sayı, zaman, olumsuzluk ve soru/iddia ayrımı korunmuşsa doğal eşdeğer anlatımları kabul et. Örneğin D14’te “yarım saat önce mi bitti?” ifadesinin kesin bir bilgiye dönüşmesi “değişti” sayılır. Tonun kaba ya da dostça oluşu bu iki bilgi puanını etkilemez.

Kişi başına en fazla 40 bilgi kontrolü vardır. **Anlam koruma oranı** = korundu / (korundu + değişti + atlandı). Eksik çıktıları ve kararsız yargıları ayrıca bildir. İki kişinin sonuçlarını ayrı ver; aynı kontrole verdikleri kararların uyuşma sayısını da raporla. Tek ifade koşulu önceki konuşmadaki olguları içermediğinden bu ölçüm yalnızca tam diyalog için hesaplanır.

## Raporlama

Her iki sonuç tablosuna kaynak metni, ham çeviriyi ve gerekçesiyle en az bir örneği ekle. İki ekseni tek puanda birleştirme. Bu sürüm yazılı, kısa ve elle seçilmiş diyaloglarla sınırlıdır. Değerlendirme tamamlanana kadar ton ve anlam puanları beklemededir.
