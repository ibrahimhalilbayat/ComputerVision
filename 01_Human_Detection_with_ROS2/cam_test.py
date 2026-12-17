import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    raise SystemExit("Camera not found. Try index 1 or 2.")

while True:
    ok, frame = cap.read()
    if not ok:
        break
    cv2.imshow("camera test", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()