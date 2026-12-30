from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8n.pt")
video_path = "samplevideo.mp4"
vid = cv2.VideoCapture(video_path)
os.makedirs("Detected", exist_ok=True)
VEHICLE_IDS = {1,2,3,5,7}
CONF_THRESHOLD = 0.25
a = True
frames = 0


while (a == True) and (frames<50) :
    
    a,b = vid.read()
    
    if (a == True) :
        results = model(b)
        for box in results[0].boxes:
            cls_id = int(box.cls[0])      
            print("Class ID = ",cls_id)
            label = model.names[cls_id]
            print("Label = ",label)       
            confidence = float(box.conf[0])  
            print("Confidence = ",confidence)
            coords = box.xyxy[0].tolist()    
            print("Coordinates = ",coords)

            
            if cls_id in VEHICLE_IDS and confidence >= CONF_THRESHOLD:
                print("ELIGIBLE = ",label, round(confidence, 3), coords)
                x1, y1, x2, y2 = map(int, coords)   
                cv2.rectangle(b, (x1, y1), (x2, y2), (0,0,255), 4)
                cv2.putText(b, f"{label} {confidence:.2f}", (x1, y1-8),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,0), 2)

        cv2.imwrite(f"Detected/frame_{frames}.png",b)
    frames += 1
vid.release()