import cv2
import numpy as np

def find_landing_pad(image_path):
    """
    Detects circular landing pad and marks center for drone landing guidance
    """

    # 1. Load image
    img = cv2.imread(r"C:\Users\Harsha\Desktop\drone project\Drone landing pad top view.jpg")
    if img is None:
        print("❌ Error: Image not found. Check file path.")
        return

    # Resize for faster & stable detection
    img = cv2.resize(img, (800, 800))
    output = img.copy()

    # 2. Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Improve contrast using Gaussian blur
    gray = cv2.GaussianBlur(gray, (9, 9), 1.5)

    # 4. Hough Circle Detection
    circles = cv2.HoughCircles(
        gray,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=150,
        param1=100,
        param2=40,
        minRadius=50,
        maxRadius=350
    )

    if circles is not None:
        circles = np.round(circles[0, :]).astype("int")

        # Choose largest circle (landing pad is usually largest)
        circles = sorted(circles, key=lambda x: x[2], reverse=True)
        x, y, r = circles[0]

        # Draw landing pad
        cv2.circle(output, (x, y), r, (0, 255, 0), 3)
        cv2.circle(output, (x, y), 5, (0, 0, 255), -1)

        # Draw crosshair
        cv2.line(output, (x - 20, y), (x + 20, y), (0, 0, 255), 2)
        cv2.line(output, (x, y - 20), (x, y + 20), (0, 0, 255), 2)

        # Text
        cv2.putText(
            output,
            "TARGET ACQUIRED",
            (x - 100, y - r - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        print(f"✅ Landing Pad Detected")
        print(f"Center Coordinates → X: {x}, Y: {y}")
        print(f"Radius → {r} pixels")

    else:
        print("❌ No Landing Pad Detected")

    # 5. Display output
    cv2.imshow("Drone Landing Pad Detection", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ---------------- RUN HERE ----------------
find_landing_pad(r"C:\Users\Harsha\Desktop\drone project\Drone landing pad top view.jpg")
