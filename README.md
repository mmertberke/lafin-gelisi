# Lafın Gelişi

“Sağ ol ya.” anahtarını bulan birine söylendiğinde teşekkür, sürpriz partiyi ağzından kaçıran birine söylendiğinde sitem taşıyabilir. TÜBİTAK BİLGE’nin Türkçe–İngilizce çeviri modeli bu farkı İngilizceye nasıl aktarıyor?

**v0.2 sonuçları:** [20 diyaloğun yan yana çevirileri, ton gözlemleri ve 40 bilgi kontrolü](benchmark_v02/SONUCLAR.md) · [30 ham model çıktısı](benchmark_v02/ceviriler.json)

**İlk pilot · v0.1.** Üç ifade, altı diyalog ve dokuz kayıtlı çeviri. [GitHub deposu](https://github.com/mmertberke/lafin-gelisi)

## Yan yana sonuçlar

Her hücrede modelin hedef ifade için ürettiği İngilizce yanıt aynen yer alıyor. Bağlam açıklamaları Türkçe diyaloğun kısa özeti.

| Türkçe ifade | Tek başına | Birinci konuşmada | İkinci konuşmada |
|---|---|---|---|
| Sağ ol ya. | **Thanks.** | Unutulan anahtarı arkadaşı getiriyor → **Thanks, man.** | Arkadaşı sürpriz partiyi ağzından kaçırıyor → **Thanks a lot.** |
| Hadi canım! | **Come on!** | Çekilişten ikisine de bilet çıkıyor → **Come on!** | Biri dağı terlikle on dakikada çıktığını söylüyor → **Come on!** |
| Kolay gelsin. | **Good luck.** | Ustaya kalan boya işinde kolaylık dileniyor → **Good luck.** | Bir gecede üç tez yazacağını söyleyen kişiye takılınıyor → **Good luck.** |

“Thanks a lot.” sürpriz parti bağlamında sitem olarak okunabiliyor. “Thanks, man.” ise daha samimi bir ses veriyor ve Türkçede açıkça bulunmayan bir hitap ekliyor. Öteki iki ifadede sözcükler sabit kaldı. Özellikle “Good luck.” cümlesinin içten veya alaycı okunmasını İngilizcede de önceki söz belirleyebilir.

Diyaloğun ilk satırında da bir anlam kayması var. Model, “çekilişte ikimize de bilet çıkmış” sözünü “we both won the lottery!” diye çevirdi. Böylece kazanılan biletlerin yerini piyangoyu kazanma iddiası aldı. [Dokuz yanıtın tam metni ve süreleri](ceviri_sonuclari.json)

## Deney nasıl yapıldı?

Üç Türkçe ifadenin her biri tek başına ve iki farklı konuşmanın son satırı olarak çevrildi. Her girdi ayrı bir istekle gönderildi. Modelden verilen metnin tamamını ek açıklama yapmadan İngilizceye çevirmesi istendi. Beklenen tonu belirten etiketler yalnızca karşılaştırma için kaydedildi. [Altı özgün diyalog](pilot.json) · [Çeviri betiği](ceviri_deneyi.py)

Ubuntu üzerinde, yaklaşık 30 GiB sistem belleğiyle, CPU üzerinde sekiz iş parçacığı kullanıldı. Çalıştırıcı llama.cpp b13171, model biçimi Q4_K_M, bağlam sınırı 512 token, yanıt sınırı 128 token, sıcaklık 0 ve tohum 42 idi. Bu dokuz istekte süreler 10,90–41,69 saniyeydi. Süreler model yüklendikten sonra ölçüldü.

Bu küçük pilotta üç ifadeden birinin İngilizce sözcük seçimi bağlamla değişti. İnsan değerlendiricilerden ton puanı toplanmadı. Bu nedenle sonuçlardan genel bir ton doğruluğu oranı çıkarılamaz.

## Benchmarkı çalıştır

Depo kökünde `python3 benchmark.py` komutu, kayıtlı pilotu model indirmeden değerlendirir. Her diyalogda son konuşma satırını alır, konuşma çizgisini ve kenar boşluklarını çıkarır, ardından bağlamsız çeviriyle karşılaştırır. Büyük harf ve noktalama farkları değişim sayılır.

| Ölçüm | BİLGE 27B Q4_K_M |
|---|---:|
| Tamamlanan istek | 9/9 |
| Hedef yanıtı değişen diyalog | 2/6 |
| En az bir bağlamda yanıtı değişen ifade | 1/3 |
| İstek başına medyan süre (CPU) | 33,38 sn |

İki değişim de “Sağ ol ya.” örneklerinde görüldü. Ölçüm sözcük seçimine ve noktalama işaretlerine duyarlıdır. Tonun uygunluğunu incelemek için iki konuşma satırını birlikte okumak gerekir. Aynı İngilizce söz iki bağlamda da uygun olabilir.

Yeni bir koşuyu yayımlanmış pilotla karşılaştırmak için aynı dokuz girdiyi ve yönergeyi kullan. Aşağıdaki yerel çalıştırma adımlarından sonra `python3 ceviri_deneyi.py --cikti yeni_kosu.json` ve ardından `python3 benchmark.py ceviri_sonuclari.json yeni_kosu.json` çalıştır. Ayrıştırıcı her bağlamlı çeviride konuşma çizgisiyle başlayan iki satır bekler. Eksik girdiler ve desteklenmeyen çıktı biçimleri hata verir.

## Yerelde tekrarlama

Aşağıdaki komutları depo kökünde, Python 3, Git, curl, CMake ve bir C++ derleyicisi bulunan Ubuntu ortamında çalıştır. GGUF dosyası 16,55 GB. Deney, resmî çeviri modelinin topluluk tarafından hazırlanmış dört bitlik kopyasını kullanır. [Özgün BİLGE modeli](https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate) · [Kullanılan GGUF sürümü](https://huggingface.co/emreseyhan/es-Bilge-gemma3-27b-translate-GGUF/tree/2026c916229ce91317294698f37406f052c9e331)

```bash
mkdir -p .local-model
curl -fL --retry 3 -C - -o .local-model/bilge-Q4_K_M.gguf \
  https://huggingface.co/emreseyhan/es-Bilge-gemma3-27b-translate-GGUF/resolve/2026c916229ce91317294698f37406f052c9e331/es-Bilge-gemma3-27b-translate-Q4_K_M.gguf
echo '037df9df1cdbd9f3fdd250e4da691a525b276e0e6f5b9181eaf476c8cd74ddf5  .local-model/bilge-Q4_K_M.gguf' | sha256sum -c -
```

Çalıştırıcıyı derle ve modeli yalnızca yerel bağlantılara aç.

```bash
git clone --depth 1 --branch b13171 https://github.com/ggml-org/llama.cpp .local-model/llama-src
cmake -S .local-model/llama-src -B .local-model/build -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_SERVER=ON
cmake --build .local-model/build --target llama-server -j 6
.local-model/build/bin/llama-server -m .local-model/bilge-Q4_K_M.gguf --host 127.0.0.1 --port 18089 -c 512 -np 1 -ngl 0 -t 8 --no-warmup
```

Sunucu hazır olduğunda ikinci bir terminalde depo kökünden `python3 ceviri_deneyi.py` çalıştır. Betik dokuz yanıtı ekrana yazar ve `ceviri_sonuclari.json` dosyasını yeni ölçümlerle günceller. Yayımlanan kayıtla farkları görmek için `git diff -- ceviri_sonuclari.json` kullanabilirsin.

Built with Bilge. [BİLGE lisans ve atıf koşulları](https://bilge.gov.tr/license/)
