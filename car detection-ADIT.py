import cv2
from ultralytics import YOLO

# Load model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_center = frame.shape[1] // 2

    left_count = 0
    right_count = 0

    # Detect only vehicles
    results = model(
        frame,
        classes=[2, 3, 5, 7],  # car, motorcycle, bus, truck
        conf=0.4,
        imgsz=320,
        verbose=False
    )

    for box in results[0].boxes:

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Center point
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        # Count lane
        if cx < frame_center:
            left_count += 1
            color = (0, 255, 0)
        else:
            right_count += 1
            color = (255, 0, 0)

        # Draw box
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        # Draw center point
        cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

    # Lane divider
    cv2.line(
        frame,
        (frame_center, 0),
        (frame_center, frame.shape[0]),
        (0, 255, 255),
        2
    )

    # Traffic decision
    if left_count > right_count:
        signal = "LEFT GREEN"
    elif right_count > left_count:
        signal = "RIGHT GREEN"
    else:
        signal = "EQUAL TRAFFIC"

    # Display counts
    cv2.putText(
        frame,
        f"Left Lane: {left_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Right Lane: {right_count}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        frame,
        signal,
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 0, 255),
        2
    )

    cv2.imshow("Smart Traffic System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()