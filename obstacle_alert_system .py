import cv2
import numpy as np

def obstacle_alert_system(image_path):
    # 1. Load the image using the raw string path
    img = cv2.imread(r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\red flag.jpg")
    if img is None:
        print("❌ Error: Image not found.")
        return

    # 2. Convert to HSV (Easier to find 'Red' than in BGR)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # 3. Define the Red Color Range
    # Red is unique because it wraps around the HSV spectrum (ends and begins)
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    # 4. Create masks for both red ranges and combine them
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    full_mask = cv2.bitwise_or(mask1, mask2)

    # 5. Creative Twist: Calculate Danger Percentage
    # Get total pixels: Height * Width
    total_pixels = img.shape[0] * img.shape[1]
    # Count only the 'white' pixels in our mask
    red_pixel_count = np.count_nonzero(full_mask)
    danger_percentage = (red_pixel_count / total_pixels) * 100

    # 6. Logic: Alert if > 10% of view is Red
    print(f"Red Surface Area Coverage: {danger_percentage:.2f}%")
    
    if danger_percentage > 10.0:
        print("🚨 DANGER: OBSTACLE DETECTED!")
        # Draw text alert on the image for the pilot
        cv2.putText(img, "DANGER: OBSTACLE", (50, 100), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)

    # 7. Display Visual Proof
    cv2.imshow("1. Original Drone Feed", img)
    cv2.imshow("2. Red Detection Mask", full_mask)
    
    cv2.waitKey(0) # Wait for keypress
    cv2.destroyAllWindows()

# --- EXECUTION ---
# Path to your image file
path = r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\red flag.jpg"
obstacle_alert_system(path)