# ⚽ AI Powered Football Analysis & Tracking

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/AI-YOLOv8-green)
![OpenCV](https://img.shields.io/badge/Computer_Vision-OpenCV-red)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

> **Yapay Zeka ile Futbol Maçlarında Oyuncu Analizi, Takibi ve Mesafe Ölçümü**

Bu proje, halısaha veya profesyonel futbol maçlarında oyuncuları yapay zeka ile tespit eder, takip eder ve **Perspektif Dönüşümü (Perspective Transformation)** tekniği kullanarak gerçek dünyadaki koşu mesafelerini hesaplar.

---

## 🎯 Özellikler

- **🔍 Nesne Tespiti (Object Detection):** YOLOv8 modeli kullanılarak her karedeki oyuncuların tespiti.
- **🆔 Oyuncu Takibi (Tracking):** ByteTrack algoritması ile oyunculara benzersiz ID atama ve takip etme.
- **📐 Perspektif Dönüşümü (Homography):** Kamera açısıyla çekilmiş görüntüyü kuş bakışı (2D) düzleme çevirerek doğru mesafe ölçümü yapma.
- **🏃‍♂️ Mesafe Hesaplama:** Pikselleri metreye dönüştürerek her oyuncunun toplam koşu mesafesini analiz etme.
- **🎨 Hareket İzi (Trails):** Oyuncuların saha üzerindeki hareket rotalarını görselleştirme.

---

## 🛠 Kullanılan Teknolojiler

Bu proje aşağıdaki açık kaynak kütüphaneler üzerine inşa edilmiştir:

| Teknoloji | Amaç |
|-----------|------|
| **Python** | Ana programlama dili. |
| **YOLOv8 (Ultralytics)** | SOTA (State-of-the-Art) nesne tespiti modeli. |
| **OpenCV** | Görüntü işleme, çizim ve perspektif dönüşümü hesaplamaları. |
| **NumPy** | Matris hesaplamaları ve veri manipülasyonu. |

---

## 🚀 Kurulum

Projeyi kendi bilgisayarınızda çalıştırmak için adımları takip edin.

### 1. Repoyu Klonlayın
```bash
git clone [https://github.com/KULLANICI_ADIN/REPO_ADIN.git](https://github.com/KULLANICI_ADIN/REPO_ADIN.git)
cd REPO_ADIN
2. Gereksinimleri Yükleyin
pip install -r requirements.txt
3. Videoyu Ekleyin
Proje klasörüne analiz etmek istediğiniz videoyu mac.mp4 adıyla ekleyin.
Harika bir fikir. GitHub'da bir projeyi "kod yığını" olmaktan çıkarıp "profesyonel bir ürün" gibi gösteren şey README.md dosyasıdır.

Senin için emojilerle desteklenmiş, teknoloji rozetleri (badges) içeren ve projenin teknik derinliğini anlatan harika bir şablon hazırladım.

Bunu kopyala, README.md dosyanın içine yapıştır ve kaydet.

Markdown

# ⚽ AI Powered Football Analysis & Tracking

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/AI-YOLOv8-green)
![OpenCV](https://img.shields.io/badge/Computer_Vision-OpenCV-red)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

> **Yapay Zeka ile Futbol Maçlarında Oyuncu Analizi, Takibi ve Mesafe Ölçümü**

Bu proje, halısaha veya profesyonel futbol maçlarında oyuncuları yapay zeka ile tespit eder, takip eder ve **Perspektif Dönüşümü (Perspective Transformation)** tekniği kullanarak gerçek dünyadaki koşu mesafelerini hesaplar.

---

## 🎯 Özellikler

- **🔍 Nesne Tespiti (Object Detection):** YOLOv8 modeli kullanılarak her karedeki oyuncuların tespiti.
- **🆔 Oyuncu Takibi (Tracking):** ByteTrack algoritması ile oyunculara benzersiz ID atama ve takip etme.
- **📐 Perspektif Dönüşümü (Homography):** Kamera açısıyla çekilmiş görüntüyü kuş bakışı (2D) düzleme çevirerek doğru mesafe ölçümü yapma.
- **🏃‍♂️ Mesafe Hesaplama:** Pikselleri metreye dönüştürerek her oyuncunun toplam koşu mesafesini analiz etme.
- **🎨 Hareket İzi (Trails):** Oyuncuların saha üzerindeki hareket rotalarını görselleştirme.

---

## 🛠 Kullanılan Teknolojiler

Bu proje aşağıdaki açık kaynak kütüphaneler üzerine inşa edilmiştir:

| Teknoloji | Amaç |
|-----------|------|
| **Python** | Ana programlama dili. |
| **YOLOv8 (Ultralytics)** | SOTA (State-of-the-Art) nesne tespiti modeli. |
| **OpenCV** | Görüntü işleme, çizim ve perspektif dönüşümü hesaplamaları. |
| **NumPy** | Matris hesaplamaları ve veri manipülasyonu. |

---

## 🚀 Kurulum

Projeyi kendi bilgisayarınızda çalıştırmak için adımları takip edin.

### 1. Repoyu Klonlayın
```bash
git clone [https://github.com/KULLANICI_ADIN/REPO_ADIN.git](https://github.com/KULLANICI_ADIN/REPO_ADIN.git)
cd REPO_ADIN
2. Gereksinimleri Yükleyin
Bash

pip install -r requirements.txt
3. Videoyu Ekleyin
Proje klasörüne analiz etmek istediğiniz videoyu mac.mp4 adıyla ekleyin.

💻 Kullanım
Proje iki aşamadan oluşur: Sahanın haritalanması ve analizin başlatılması.

Adım 1: Sahanın Köşelerini Belirleme
Kamera açısını düzeltmek için sahadaki referans bir dikdörtgenin (örneğin ceza sahası) 4 köşesini seçmelisiniz.
python koordinat_bulucu.py
Açılan pencerede sırasıyla Sol-Üst -> Sağ-Üst -> Sağ-Alt -> Sol-Alt noktalarına tıklayın ve terminaldeki koordinatları kopyalayın.
Kopyaladığınız koordinatları main.py dosyasındaki src_points dizisine yapıştırın ve uygulamayı çalıştırın.
python main.py
🧠 Nasıl Çalışır? (Teknik Detay)
Detection: YOLOv8n modeli video karesini tarar ve "person" sınıfına ait nesneleri bulur.

Tracking: Tespit edilen nesneler kareler arasında eşleştirilir. Eğer bir oyuncu bir sonraki karede de aynı yerdeyse, ona aynı ID verilir.

Transformation: OpenCV getPerspectiveTransform fonksiyonu ile yamuk kamera görüntüsü, 2 boyutlu düz bir haritaya (kuş bakışı) çevrilir.

Calculation: Oyuncunun video üzerindeki hareketi (piksel), harita üzerindeki harekete (metre) dönüştürülür ve kümülatif olarak toplanır.
