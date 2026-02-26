import cv2

RTMP_URL = "rtmp://127.0.0.1/live/chasing"

cap = cv2.VideoCapture(RTMP_URL)

if not cap.isOpened():
    print("No se pudo abrir el stream RTMP")
    exit()

print("ok")

while True:
    ret, frame = cap.read()
    if not ret:
        print("frame lost")
        break

    cv2.imshow("Chasing GO 2 - RTMP Stream", frame)

    # Presiona Q para salir
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
