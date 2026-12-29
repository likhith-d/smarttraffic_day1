from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")
img_path = "CroppedFrames/edited1.png"
img = cv2.imread(img_path)   
results = model(img_path)
VEHICLE_IDS = {1,2,3,5,7}
CONF_THRESHOLD = 0.39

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
        x1, y1, x2, y2 = map(int, coords)   # floats -> whole pixel ints
        cv2.rectangle(img, (x1, y1), (x2, y2), (0,0,255), 4)
        cv2.putText(img, f"{label} {confidence:.2f}", (x1, y1-8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,0), 2)

cv2.imwrite("PyTorch_Print.png", img)
