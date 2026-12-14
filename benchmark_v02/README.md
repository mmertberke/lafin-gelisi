# Lafın Gelişi v0.2 · Ölçüm protokolü

Önceki konuşmayı görmek, son sözün İngilizcede ifade ettiği tonu iyileştiriyor mu? Ayrıca model diyaloğu çevirirken somut bilgileri ne kadar koruyor? Bu iki sorunun paydaları ve değerlendirme birimleri farklıdır.

## Sabit girdiler

[Veri seti](diyaloglar.json) ilk pilottan farklı on ifade içerir. Her ifade, yazımı ve noktalaması sabit tutularak iki özgün konuşmanın son satırına yerleştirildi. Her diyalogda amaçlanan bir ton ve ilk konuşma satırından iki anlam kontrolü var. Ton etiketleri yazarın amaçladığı okumayı gösterir; bir konuşmayı farklı yorumlayan değerlendirici gerekçesini kaydedebilir.

İlk çalıştırmadan önce bu dizinin Git commit kimliğini kaydet. Model, model dosyasının SHA-256 değeri, çeviri yönergesi, üretim ayarları ve çalıştırıcı sürümü iki koşulda aynı kalsın. Pilotun İngilizceye çeviri yönergesiyle 10 tek ifade ve 20 tam diyaloğu ayrı istekler olarak çalıştır. Modele yalnızca çevrilecek metni ver. Her yanıtı düzenlemeden, girdi kimliği ve bitiş durumu ile sakla. Kesilen veya konuşmacı satırları güvenle ayrılamayan çıktıyı işaretle; eksik sayısını bildir.

## Çıktıların karşılaştırılması

Her diyalog için Türkçe girdiyi, bağlamsız İngilizce karşılığı ve modelin tam İngilizce diyaloğunu yan yana yayımla. Son satırın iki koşuldaki çevirisini karşılaştır. Yalnızca konuşma çizgisini ve kenar boşluklarını kaldır. Değişen yanıt sayısını geçerli diyalog sayısıyla birlikte bildir. Aynı çeviri iki koşulda da uygun olabilir.

## Ton ve anlam gözlemleri

Ton için beklenen konuşma işlevini ve modelin kullandığı İngilizce ifadeyi göster. Örneğin bir sitemi destekleyen sözcük varsa alıntıla. Yorum yalnızca önceki cümleden çıkarılabiliyorsa bunu belirt. Ton gözlemleri nitel yorum olarak kalır.

Anlam için her diyalogdaki önceden belirlenen iki olguyu tam çeviriyle karşılaştır. Her olgu için kaynak sözü ve İngilizce karşılığını göster. Korunan, değişen, atlanan ve karar verilemeyen bilgileri ayrı say. Tamamlanan diyaloglar üzerinden paydaları ve eksik çıktıları bildir. Yorum yapılırken hangi sözcüğün veya ilişkinin değiştiği metinde izlenebilmelidir.

## Sürüm kaydı

İlk veri seti 0651623 sürümünde sabitlendi. Model çalıştırılmadan önce protokol, oy ve puan toplamadan doğrudan çıktı karşılaştırması yapacak şekilde güncellendi. Altı diyalogluk önceki pilot ve bu 20 diyalogluk set ayrı raporlanır.
