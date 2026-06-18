try:
    import cv2
except ImportError as e:
    raise ImportError("OpenCV is not installed. Install it with: pip install opencv-python") from e
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Split into 3 channels (BGR)
    b, g, r = cv2.split(frame)

    # Black canvas
    black_canvas = np.zeros_like(b)

    # Create single color images
    blue_only = cv2.merge([b, black_canvas, black_canvas])
    green_only = cv2.merge([black_canvas, g, black_canvas])
    red_only = cv2.merge([black_canvas, black_canvas, r])

    # Show images (correct format)
    cv2.imshow("Blue Only", blue_only)
    cv2.imshow("Green Only", green_only)
    cv2.imshow("Red Only", red_only)
    cv2.imshow("Original", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()