import cv2

cap = cv2.VideoCapture(0)

# Default text color (Green)
font_color = (0, 255, 0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Centered box
    frame_h, frame_w, _ = frame.shape

    box_w = 300
    box_h = 300

    x = (frame_w - box_w) // 2
    y = (frame_h - box_h) // 2

    # Draw rectangle
    cv2.rectangle(
        frame,
        (x, y),
        (x + box_w, y + box_h),
        (100, 0, 0),
        5
    )

    # Draw label
    cv2.putText(
        frame,
        "Aaj kuch tufani karte hai",
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9 ,
        font_color,
        2
    )

    cv2.putText(
        frame,
        "r,g,b daba ke dikha de tu",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 0, 0),
        2
    )

    cv2.imshow("Video with Bounding Box and Label", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        font_color = (0, 0, 255)      

    elif key == ord('g'):
        font_color = (0, 255, 0)      

    elif key == ord('b'):
        font_color = (255, 0, 0)      

   

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()