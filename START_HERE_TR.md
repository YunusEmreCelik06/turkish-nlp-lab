# Adım adım başlangıç (Windows veya macOS/Linux)

Bu ilk sürüm yapay zekâ destekli hazırlanmıştır. Amacımız CV'ye yalnızca gerçekten
anlayıp uyguladığın çalışmayı yazmak. Samsung ile bağlantılı bir iş ürünü değildir.

## 1. Klasörü aç
ZIP'i çıkar. VS Code'da TurkishNLPLab klasörünü aç; Terminal > New Terminal.

Windows PowerShell'de Python sürümünü kontrol et:
```powershell
py -3.12 --version
py -3.12 -m unittest discover -s tests -v
py -3.12 -m src.cli check-data
py -3.12 -m src.cli classify "IŞIĞI AÇ"
py -3.12 -m src.cli evaluate
```
Python 3.12 yoksa, Python 3.10+ kullanan `python` komutuyla aynı işlemi yap.
Başka paket veya API anahtarı gerekmez.

## 2. Kendi örneklerini dene
```powershell
py -3.12 -m src.cli classify "Saat 07:30 için alarm kur"
py -3.12 -m src.cli classify "10 dakika zamanlayıcı başlat"
```
Önce beklediğin sınıfı tahmin et; sonra çıktıya bak. normalized, intent, matches
ve slots alanlarını kendi cümlelerinle açıkla.

## 3. Gerçek dil çalışmanı ekle
data/human_test_template.csv dosyasını kopyala, adını human_test.csv yap.
12 özgün Türkçe cümle yaz ve her birini rehbere göre etiketle. Altı etiketten
ikişer örnek iyi bir başlangıçtır. Özellikle ekler, yazım varyasyonları, belirsiz
komutlar ve kapsam dışı cümleler düşün. Etiketleri tahminlere bakmadan tamamla.
Kararlarını ve tarihini docs/HUMAN_REVIEW.md adlı yeni bir belgede kaydet.
```powershell
py -3.12 -m src.cli evaluate --dataset data/human_test.csv --out reports/human_baseline
```

## 4. Gerçek LLM çıktıları
README'deki LLM adımını takip et. Modelin gerçekten verdiği JSON'u sakla,
etiketleri veya sonucu elle değiştirme. Model adı, tarih ve prompt kaydedilmeli.
Modelin başarısını hesaplayan araç hazır ama henüz gerçek LLM testi yapılmadı.

## 5. Kişisel katkı ve Git
reports/baseline/errors.csv içindeki hatalardan 3 tanesini açıklamayı öğren.
Bir yeni kuralı önce yeni bir geliştirme örneğiyle dene; sabit test setini sonuca
göre tekrar tekrar değiştirme. Yeni sürümü ayrı raporla. Git deposu oluşturup
değişikliklerini ayrı commitlerle kaydet; CV'ye GitHub bağlantısı yalnızca gerçekten
yayımladığında eklenecek. AI yardımını gizleme.
