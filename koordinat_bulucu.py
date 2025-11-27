import cv2

# Videonun adını buraya yaz
video_path = "mac.mp4" 

def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Tıklanan Nokta: [{x}, {y}]")
        # Tıklanan yere kırmızı nokta koy
        cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)
        cv2.imshow("Koordinat Secici", frame)

cap = cv2.VideoCapture(video_path)
ret, frame = cap.read()

if not ret:
    print("Video okunamadı!")
    exit()

print("Lütfen sahadaki referans alacağımız dikdörtgenin 4 köşesine tıkla.")
print("Sıra: Sol-Üst -> Sağ-Üst -> Sağ-Alt -> Sol-Alt")
print("İşin bitince terminaldeki sayıları kopyala.")

cv2.imshow("Koordinat Secici", frame)
cv2.setMouseCallback("Koordinat Secici", mouse_callback)

cv2.waitKey(0)
cv2.destroyAllWindows()