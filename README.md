# Gerçek Zamanlı Hareket Algılama ve Uyarı Uygulaması

Kamera görüntüsü üzerinden gerçek zamanlı hareket tespiti yapan ve hareket algılandığında otomatik e-posta bildirimi gönderen Python, OpenCV ve Streamlit tabanlı görüntü işleme uygulaması.

## Proje Hakkında

Bu uygulama, webcam akışını kare kare analiz ederek arka plandaki değişimleri tespit etmek ve güvenlik/izleme amaçlı anlık uyarı üretmek amacıyla geliştirildi. Kamera kontrolü ve canlı görüntü akışı Streamlit arayüzü üzerinden yönetilirken, görüntü işleme ve hareket analizi OpenCV ile gerçekleştirilir.

## Özellikler

* **Canlı Kamera Akışı:** OpenCV (`cv2.VideoCapture`) ile webcam görüntüsünün yakalanması, yatay aynalama (`cv2.flip`) ve Streamlit uyumluluğu için RGB renk formatına dönüştürülmesi.
* **Hareket ve Kontur Tespiti:** Ardışık kareler arasındaki farkın hesaplanması, eşik değer (`cv2.threshold`) uygulaması ve hareket algılanan bölgelerin çerçeve içine alınması.
* **Zaman Damgalı Kayıt ve Bildirim:** Hareket tespit edildiği anda `datetime` bilgisiyle birlikte yakalanan karenin belirlenen e-posta adresine otomatik olarak gönderilmesi.
* **Web Arayüzü:** Streamlit üzerinden kamerayı tek tuşla başlatma ve canlı görüntüyü tarayıcıdan takip etme imkanı.

## Kullanılan Teknolojiler

* Python
* OpenCV (`opencv-python`)
* Streamlit
* smtplib / email

## Kurulum ve Çalıştırma

Projeyi yerel ortamda çalıştırmak için:

1. Depoyu klonlayın:
   ```bash
   git clone [https://github.com/nisanurs7/realtime-motion-detector.git](https://github.com/nisanurs7/realtime-motion-detector.git)
   cd realtime-motion-detector
