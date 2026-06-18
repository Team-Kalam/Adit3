try:
    import cv2
except ImportError:
    raise ImportError('OpenCV is not installed. Install it with pip install opencv-python')

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError('Unable to open video capture device')

while True:
    ret, frame = cap.read()

    if not ret:
        break

    x, y, w, h = 100, 100, 300, 300

    # Draw rectangle
    cv2.rectangle(frame, (x, y), (x + w, y + h), (100, 244, 194), 10)

    
    label = "GG"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.8
    font_color = (194, 244, 194)   # Green
    thickness = 2

    # Draw label
    cv2.putText(
        frame,
        label,
        (x, y - 10),
        font,
        font_scale,
        font_color,
        thickness
    ) 

    cv2.imshow("Video with Bounding Box and Label", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()