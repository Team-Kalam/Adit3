try:
    import cv2  # type: ignore[import]
except ImportError:
    raise ImportError("OpenCV is not installed. Install it with 'pip install opencv-python'.")

cam = cv2.VideoCapture(0)
while True:
   
   
   
  
    ret, frame = cam.read()
    
    if not ret:
        break

    cv2.line(frame, (frame.shape[1], 0), (0, frame.shape[0]), (0, 255, 0), 9)
    cv2.line(frame,(0,0), (frame.shape[1],frame.shape[0]), (77, 66, 55), 9)
    cv2.circle(frame, (frame.shape[1]//2, frame.shape[0]//2), 150, (255, 255, 255), 50) 
   
   
   
    cv2.imshow('video', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):   
        break 

cam.release()
cv2.destroyAllWindows()