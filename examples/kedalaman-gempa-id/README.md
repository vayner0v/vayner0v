# Mengapa dua gempa bisa sama-sama berlabel 10 km?

[Edward Amirain, Vaynerov Technologies](https://vaynerov.com/about#founder)

Bayangkan Anda membuat peta gempa Indonesia. Supaya mudah dibaca di ponsel, kedalaman ditampilkan dalam kilometer bulat. Gempa di dekat Labuan Lombok dan gempa di dekat Padangsidimpuan kini sama-sama berlabel “10 km”. Bolehkah keterangan peta menyebut keduanya diukur pada kedalaman yang sama?

Belum tentu. Dalam dua catatan USGS ini, angka kedalaman selalu disertai keterangan tentang cara menentukannya. Keterangan itulah yang membedakan kedua gempa.

## Labuan Lombok, 8 Desember 2026 (UTC)

Untuk gempa bermagnitudo 5,0 ini, catatan USGS memuat nilai 10.000 meter dan jenis kedalaman `operator assigned`. Artinya, analis menetapkan nilai kedalaman dalam perhitungan lokasi gempa. USGS menjelaskan bahwa angka 10 km kadang dipakai ketika data belum cukup untuk menentukan kedalaman dengan andal. Kode peristiwa ini adalah `us6000ugww`.

[Buka catatan asli Labuan Lombok (QuakeML)](https://earthquake.usgs.gov/product/origin/us6000ugww/us/1796692736040/quakeml.xml) · [Mengapa USGS kadang memakai kedalaman tetap 10 km?](https://www.usgs.gov/faqs/why-do-so-many-earthquakes-occur-a-depth-10km)

## Padangsidimpuan, 2 November 2026 (UTC)

Untuk gempa bermagnitudo 4,2 ini, nilainya 9.984 meter dan jenis kedalamannya `from location`. Kedalaman diperoleh dari perhitungan lokasi gempa. Jika dibagi 1.000, hasilnya 9,984 km. Angkanya baru menjadi 10 km saat dibulatkan untuk ditampilkan. USGS mencantumkan ketidakpastian kedalaman sekitar 4,9 km pada tingkat kepercayaan 90%. Tiga angka di belakang koma menunjukkan bagaimana nilai itu dicatat. Kode peristiwa ini adalah `us7000txk0`.

[Buka catatan asli Padangsidimpuan (QuakeML)](https://earthquake.usgs.gov/product/origin/us7000txk0/us/1795458830040/quakeml.xml)

## Coba periksa sendiri

Buka salah satu catatan di atas dan cari `preferredOriginID`. Salin pengenalnya, lalu cari elemen `origin` dengan `publicID` yang sama. Di dalam elemen itulah Anda bisa membandingkan `value` di bawah `depth` dengan `depthType`. Tautannya menunjuk ke versi arsip yang dipakai untuk latihan ini.

Untuk legenda peta, “10 km” masih enak dibaca. Simpan nilai asli dan jenis kedalamannya untuk panel rincian. Pembaca yang mengetuk titik pertama bisa melihat “10 km, ditetapkan analis”. Untuk titik kedua, panel bisa menampilkan “9,984 km, hasil perhitungan lokasi”. Jika sumber lain tidak mencantumkan jenis kedalaman, tulis “cara penentuan tidak dicantumkan”. Menebak dari angka bulat saja akan membuat kedua titik tadi tampak sama.

*Catatan studio.* Project Tremor, buatan Vaynerov Technologies, menempatkan titik gempa di dalam penampang Bumi menggunakan kedalaman dari katalog USGS. Daftar peristiwanya berubah seiring pembaruan katalog. Kedua contoh di atas bisa diperiksa langsung lewat arsip USGS.

[Jelajahi Project Tremor](https://vaynerov.com/tremor) · [Bagaimana studio membuat petanya](https://vaynerov.com/articles/tremor-is-live)

*Artikel disusun dengan bantuan AI. Data gempa berasal dari U.S. Geological Survey.*
