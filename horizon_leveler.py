import cv2
import numpy as np

def level_horizon(image_path, tilt_angle):
    """
    Horizon leveling using rotation + border padding
    (Drone camera stabilization method)
    """

    # 1. Load image correctly
    img = cv2.imread(r"C:\Users\Harsha\Desktop\drone project\img3 tilt.jpg")
    if img is None:
        print(f" Error: Image not found at {image_path}")
        return

    (h, w) = img.shape[:2]
    center = (w // 2, h // 2)

    # 2. Rotation matrix (negative to counter tilt)
    rotation_matrix = cv2.getRotationMatrix2D(center, -tilt_angle, 1.0)

    # 3. Rotate image with border replication (NO BLACK CORNERS)
    leveled_img = cv2.warpAffine(
        img,
        rotation_matrix,
        (w, h),
        flags=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE
    )

    # 4. Display results
    cv2.imshow("1. Original Drone Feed", img)
    cv2.imshow("2. Horizon Leveled Output", leveled_img)

    print(f"Horizon corrected by {-tilt_angle} degrees")
    print("Border replication used instead of cropping (industry standard)")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# --- EXECUTION ---
path = r"C:\Users\Harsha\Desktop\drone project\img3 tilt.jpg"
level_horizon(path, 15)
