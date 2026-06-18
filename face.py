import importlib

try:
    cv2 = importlib.import_module('cv2')
except ImportError:
    raise SystemExit('OpenCV is not installed. Install it with `pip install opencv-python`.')

try:
    mp = importlib.import_module('mediapipe')
except ImportError:
    raise SystemExit('MediaPipe is not installed. Install it with `pip install mediapipe`.')

mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise SystemExit('Unable to open video capture')

while True:
    ret, frame = cap.read()
    if not ret:
        break
    h, w, _ = frame.shape
    results = face_detection.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    if results.detections:
        for detection in results.detections:
            bboxC = detection.location_data.relative_bounding_box
            x1, y1, w1, h1 = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)
            cv2.rectangle(frame, (x1, y1), (x1 + w1, y1 + h1), (0, 255, 0), 2)    
    cv2.imshow('Face Detection', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows() 