import cv2
import numpy as np

def night_vision_booster(image_path, brightness_increase=50):
    # 1. Load the dark image
    img = cv2.imread(r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\DIM IMAGE.jpg")
    if img is None:
        print(" Error: Image not found.")
        return

    # 2. Brightness Logic with the Creative Twist (Overflow Protection)
    # original_img + 50: Adds brightness to every pixel (Vectorized)
    # np.clip(..., 0, 255): Ensures no pixel value goes above 255
    # .astype(np.uint8): Converts data back to 8-bit image format
    enhanced_img = np.clip(img.astype(np.int16) + brightness_increase, 0, 255).astype(np.uint8)

    # 3. Display Results for Visual Proof
    cv2.imshow("1. Original Low-Light Feed", img)
    cv2.imshow("2. Night Vision Enhanced Feed", enhanced_img)
    
    print(f" Mission Accomplished: Image brightness increased by {brightness_increase}.")
    print(" Efficiency Note: Used np.clip() to prevent pixel overflow without loops.")
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# --- EXECUTION ---
# Use an image that looks dark or was taken in low light
path = r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\DIM IMAGE.jpg"
night_vision_booster(path, brightness_increase=60)