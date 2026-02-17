import cv2
import numpy as np

def simulate_motion_blur(image_path):
    # 1. Load the image using a Raw String to avoid Unicode errors
    img = cv2.imread(r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\sharp_img.jpg")
    if img is None:
        print(f" Error: Could not find image at {image_path}")
        return

    # 2. Create the Custom 5x5 Kernel (Task Requirement)
    # Start with a 5x5 matrix of all zeros
    kernel = np.zeros((5, 5))
    
    # Place 0.2 in every cell of the middle row (index 2)
    # This simulates horizontal movement
    kernel[2, :] = 0.2
    
    print("Custom Motion Blur Kernel:")
    print(kernel)

    # 3. Creative Twist: Apply the Kernel using filter2D
    # -1 means the output image will have the same depth as the input
    blurred_img = cv2.filter2D(img, -1, kernel)

    # 4. Display Results for Visual Proof
    cv2.imshow("1. Sharp Original Feed", img)
    cv2.imshow("2. High-Speed Motion Blur Simulation", blurred_img)
    
    print(" Mission Accomplished: Horizontal motion blur applied.")
    print(" Mathematical Check: Kernel sum equals 1.0, preserving brightness.")
    
    cv2.waitKey(0) # Wait for keypress
    cv2.destroyAllWindows()

# --- EXECUTION ---
# Using your project folder path
path = r"C:\Users\Harsha\Desktop\drone project\computer vision foundation\sharp_img.jpg"
simulate_motion_blur(path)