# Gerçek Zamanlı Hareket Algılama ve Uyarı Uygulaması

Kamera görüntüsü üzerinden gerçek zamanlı hareket tespiti yapan ve hareket algılandığında çoklu iş parçacığı (threading) mimarisiyle anlık e-posta bildirimi gönderen Python ve OpenCV tabanlı görüntü işleme uygulaması.

## Proje Hakkında

Bu uygulama, webcam akışını kare kare analiz ederek arka plandaki değişimleri tespit etmek ve güvenlik/izleme amaçlı anlık uyarı üretmek amacıyla geliştirildi. Arka plan fark analizi ve kontur tespitiyle hareketli nesneler çerçevelenir; nesne kadrajdan çıktığı anda yakalanan orta kare e-posta olarak iletilir ve geçici görsel dosyaları otomatik olarak temizlenir.

## Özellikler

* **Gerçek Zamanlı Hareket ve Kontur Tespiti:** OpenCV (`cv2.absdiff`, `cv2.threshold`, `cv2.findContours`) kullanılarak arka plan değişimlerinin analiz edilmesi ve hareketli nesnelerin yeşil çerçeve içine alınması.
* **Asenkron E-posta Bildirimi (`threading`):** Görüntü akışını dondurmadan arka planda SMTP üzerinden otomatik e-posta bildirimi gönderilmesi.
* **Otomatik Dosya Temizliği:** Program sonlandırıldığında geçici olarak kaydedilen görüntü karelerinin (`images/*.png`) arka plan iş parçacığıyla temizlenmesi.

## Kullanılan Teknolojiler

* Python
* OpenCV (`opencv-python`)
* Threading (`threading`)
* smtplib / EmailMessage / filetype

## Kurulum ve Çalıştırma

Projeyi yerel ortamda çalıştırmak için:

1. Depoyu klonlayın:
   ```bash
   git clone [https://github.com/nisanurs7/realtime-motion-detector.git](https://github.com/nisanurs7/realtime-motion-detector.git)
   cd realtime-motion-detector
