import cv2
import numpy as np
import math
from ultralytics import YOLO
from collections import defaultdict

# --- AYARLAR ---
GERCEK_SAHA_UZUNLUGU = 40  # Metre
RADAR_GENISLIK = 500
RADAR_YUKSEKLIK = 800
PIKSEL_METRE_ORANI = GERCEK_SAHA_UZUNLUGU / RADAR_YUKSEKLIK
IZ_UZUNLUGU = 50 # Oyuncunun arkasından gelen izin uzunluğu (kare sayısı)

# --- MODEL VE VIDEO ---
model = YOLO('yolov8n.pt')
video_path = "mac.mp4"
cap = cv2.VideoCapture(video_path)

# --- KOORDINATLAR (Senin verdiğin noktalar) ---
src_points = np.float32([
    [107, 134], [512, 68], [730, 117], [221, 367]
])
dst_points = np.float32([
    [0, 0], [RADAR_GENISLIK, 0], [RADAR_GENISLIK, RADAR_YUKSEKLIK], [0, RADAR_YUKSEKLIK]
])
matrix = cv2.getPerspectiveTransform(src_points, dst_points)

# --- HAFIZA ---
onceki_konumlar = {} 
toplam_mesafeler = {}

# YENİ: İz geçmişini tutmak için bir sözlük
# defaultdict(list), eğer bir ID ilk kez geliyorsa otomatik boş liste [] oluşturur.
track_history = defaultdict(list)

print("Sistem Başlatıldı. Mesafeler ölçülüyor ve izler çiziliyor...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Takip Yap
    results = model.track(frame, persist=True, tracker="bytetrack.yaml", verbose=False)
    radar_map = np.zeros((RADAR_YUKSEKLIK, RADAR_GENISLIK, 3), dtype=np.uint8)

    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu()
        track_ids = results[0].boxes.id.int().cpu().tolist()

        for box, track_id in zip(boxes, track_ids):
            x1, y1, x2, y2 = box
            ayak_x = (x1 + x2) / 2
            ayak_y = y2 

            # --- YENİ: İZ BIKARMA ---
            # 1. Şu anki ayak pozisyonunu (video üzerindeki) al
            current_center = (int(ayak_x), int(ayak_y))
            
            # 2. Geçmişe ekle
            track_history[track_id].append(current_center)
            
            # 3. Geçmiş çok uzadıysa en eskiyi sil (Performans için)
            if len(track_history[track_id]) > IZ_UZUNLUGU:
                track_history[track_id].pop(0)

            # 4. İzi çiz (Sarı renk: (0, 255, 255))
            # OpenCV polylines fonksiyonu noktaları birleştirir
            points = np.hstack(track_history[track_id]).astype(np.int32).reshape((-1, 1, 2))
            cv2.polylines(frame, [points], isClosed=False, color=(0, 255, 255), thickness=2)


            # --- MESAFE VE RADAR KISMI (Eski kodun aynısı) ---
            point = np.array([[[ayak_x, ayak_y]]], dtype=np.float32)
            transformed_point = cv2.perspectiveTransform(point, matrix)
            tx = int(transformed_point[0][0][0])
            ty = int(transformed_point[0][0][1])

            if track_id in onceki_konumlar:
                eski_x, eski_y = onceki_konumlar[track_id]
                mesafe_piksel = math.sqrt((tx - eski_x)**2 + (ty - eski_y)**2)
                if mesafe_piksel > 2:
                    mesafe_metre = mesafe_piksel * PIKSEL_METRE_ORANI
                    if track_id not in toplam_mesafeler: toplam_mesafeler[track_id] = 0
                    toplam_mesafeler[track_id] += mesafe_metre
            onceki_konumlar[track_id] = (tx, ty)

            # Çizimler
            kosulan_metre = toplam_mesafeler.get(track_id, 0)
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
            etiket = f"ID:{track_id} | {kosulan_metre:.1f}m"
            cv2.putText(frame, etiket, (int(x1), int(y1)-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

            if 0 <= tx < RADAR_GENISLIK and 0 <= ty < RADAR_YUKSEKLIK:
                cv2.circle(radar_map, (tx, ty), 5, (255, 255, 255), -1) 
                cv2.putText(radar_map, f"{track_id}", (tx+5, ty), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

    # Görüntüleri Göster
    frame_resized = cv2.resize(frame, (800, 600))
    cv2.imshow("Mac Analizi + Izler", frame_resized)
    # Radar penceresini kapattım, sadece videoya odaklanalım. İstersen açabilirsin.
    # cv2.imshow("Canli Radar", radar_map) 

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()