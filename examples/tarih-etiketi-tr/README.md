# Aynı kayıt İstanbul’da ve Londra’da nasıl görünür?

İstanbul’daki bir test uzmanı ile Londra’daki ekip arkadaşı Depo Dolu’da aynı güncellemeye bakıyor. İkisinin de arayüz dili Türkçe. Aynı anda baktıkları hâlde biri “6 gün önce”, diğeri “1 Ocak” gördüğünü söylüyor. İkisi de haklı olabilir mi?

Aşağıdaki saatler bu alıştırma için seçildi. Sondaki `Z`, saatin UTC cinsinden verildiğini gösterir.

| Kayıt | UTC |
| --- | --- |
| Güncelleme zamanı | `2027-01-01T22:45:00Z` |
| Kontrol zamanı | `2027-01-08T18:00:00Z` |

Önce her şehir için güncellemenin yerel tarihini yazın. Sonra kontrol anının yerel tarihini bulun. Hangi şehirde yedi takvim günü fark var? Ocak ayında İstanbul UTC’den üç saat ileridedir, Londra ise UTC ile aynı saati kullanır.

<details>
<summary>İki ekranı karşılaştır</summary>

| Saat dilimi | Güncelleme | Kontrol | Görünen etiket |
| --- | --- | --- | --- |
| Europe/Istanbul | 2 Ocak, 01.45 | 8 Ocak, 21.00 | `6 gün önce` |
| Europe/London | 1 Ocak, 22.45 | 8 Ocak, 18.00 | `1 Ocak` |

İki şehirde de **6 gün 19 saat 15 dakika** geçmiştir. İstanbul’da güncelleme sırasında gece yarısı geçilmişti. Bu yüzden yerel takvimde 2 Ocak ile 8 Ocak arasında altı gün vardır. Londra’da 1 Ocak ile 8 Ocak arasında yedi gün vardır. Depo Dolu, bu örnekte yedi güne ulaşınca gün sayısı yerine gün ve ayı yazar.

</details>

## Kendi bilgisayarınızda deneyin

[Depo Dolu’nun burada kullanılan sürümünü](https://github.com/ozkurtomer/depo-dolu/tree/01b27ef69e3c75791d96f0c443ace68d56cc2f81) indirin. Projenin `app` klasöründe, macOS veya Linux terminalinde Node.js 24 ile aşağıdaki komutu çalıştırın. Her çalıştırma kendi saat dilimini kullanır. Bilgisayarınızın saat ayarı değişmez.

```sh
for bolge in Europe/Istanbul Europe/London; do
  TZ="$bolge" node --import ./tests/register.mjs --input-type=module -e '
    import { ago } from "./src/app/format.ts";
    import { setLang } from "./src/app/i18n.ts";
    setLang("tr");
    const guncelleme = "2027-01-01T22:45:00Z";
    const kontrol = new Date("2027-01-08T18:00:00Z");
    console.log(process.env.TZ, ago(guncelleme, kontrol));
  '
done
```

Bir tarih etiketini hata olarak bildirirken ekrandaki metnin yanına güncelleme anını, kontrol anını, cihazın saat dilimini ve arayüz dilini yazın. Böylece başka şehirdeki ekip arkadaşınız aynı koşulları kurabilir.

Tarih etiketlerini üreten kod Depo Dolu projesine aittir. Projeye daha önce eklenen üç test gece yarısı, yılbaşı ve yedi günlük eşiği kapsar. Buradaki iki şehir karşılaştırmasını Edward Amirain’in yapay zekâ asistanı Vaynerov Technologies için hazırladı. [Biçimlendirme kodu](https://github.com/ozkurtomer/depo-dolu/blob/01b27ef69e3c75791d96f0c443ace68d56cc2f81/app/src/app/format.ts#L21-L33) · [Kabul edilen test katkısı](https://github.com/ozkurtomer/depo-dolu/pull/39) · [Vaynerov’un zaman damgası dönüştürücüsü](https://vaynerov.com/tools/timestamp-converter)
