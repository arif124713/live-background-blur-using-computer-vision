import numpy as np
import cv2
from ultralytics import YOLO
model= YOLO('yolo11n-seg.pt')


def background_blur(image_path):
  results= model(image_path)
  r= results[0]
  masks= r.masks.data.cpu().numpy()
  mask=0
  for i,value in enumerate(masks):
    mask+=masks[i]
  mask = (mask * 255).astype(np.uint8)
  # Read the original image
  img = cv2.imread(image_path)
  mask_resized = cv2.resize(mask, (img.shape[1], img.shape[0]))
  mask_rgb = cv2.merge([mask_resized, mask_resized, mask_resized])
  mask_inv = cv2.bitwise_not(mask)
  inv_mask_resized = cv2.resize(mask_inv, (img.shape[1], img.shape[0]))
  inv_mask_rgb= cv2.merge([inv_mask_resized ,inv_mask_resized , inv_mask_resized ])

  bg_removed= cv2.bitwise_and(img,mask_rgb )
  #background removed image
  blurred_img = cv2.GaussianBlur(img, (105, 105), 0)
  b_i_m= cv2.bitwise_and(blurred_img, inv_mask_rgb)
  final_result= cv2.add(bg_removed, b_i_m)
  return final_result

img= "F:\download\Arif Hussain.jpeg"

output= background_blur(img)
cv2.imshow('frame', output)
cv2.waitKey(0)