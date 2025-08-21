import numpy as np
import cv2
from ultralytics import YOLO
model= YOLO('yolo11n-seg.pt')


def background_blur(frame):
  results= model(frame)
  r= results[0]
  masks= r.masks.data.cpu().numpy()
  mask=0
  for i,value in enumerate(masks):
    mask+=masks[i]
  mask = (mask * 255).astype(np.uint8)
  # Read the original image
  #img = cv2.imread(image_path)
  mask_resized = cv2.resize(mask, (frame.shape[1], frame.shape[0]))
  mask_rgb = cv2.merge([mask_resized, mask_resized, mask_resized])
  mask_inv = cv2.bitwise_not(mask)
  inv_mask_resized = cv2.resize(mask_inv, (frame.shape[1], frame.shape[0]))
  inv_mask_rgb= cv2.merge([inv_mask_resized ,inv_mask_resized , inv_mask_resized ])

  bg_removed= cv2.bitwise_and(frame,mask_rgb )
  #background removed image
  blurred_img = cv2.GaussianBlur(frame, (105, 105), 0)
  b_i_m= cv2.bitwise_and(blurred_img, inv_mask_rgb)
  final_result= cv2.add(bg_removed, b_i_m)
  return final_result

cap= cv2.VideoCapture(0)

while True:
    ret, frame= cap.read()
    output= background_blur(frame)
    cv2.imshow('frame', output)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()