This repository contains a collection of foundational Computer Vision modules simulating real-world drone vision systems.

The projects focus on low-level image manipulation using matrix operations and vectorized NumPy techniques to build strong core understanding of image processing fundamentals.

Developed using:

.Python

.OpenCV

.NumPy

.VS Code

Core Concepts Covered

1. Image representation as NumPy arrays

2. BGR vs HSV color spaces

3. Circle detection using Hough Transform

4. Affine transformations and rotation matrices

5. Color thresholding and masking

6. Pixel intensity manipulation with overflow control

7. Custom kernel convolution

8. Vectorized NumPy operations for computational efficiency


Project Modules

1. Landing Pad Finder (Shape Detection)

Detects circular landing pads in a downward-facing drone image.

Techniques Used:

Grayscale conversion

cv2.HoughCircles()

NumPy coordinate rounding

Center crosshair marking

Outcome:
Accurate circle detection with calculated center coordinates. 

2. Horizon Leveler (Image Stabilization)

Corrects drone tilt using rotation transformation.

Techniques Used:

cv2.getRotationMatrix2D()

cv2.warpAffine()

NumPy slicing for cropping unwanted black regions

Outcome:
Stabilized image with corrected horizon alignment.

3. Obstacle Alert System (Red Zone Detection)

Detects red "No-Fly Zones" using HSV color masking.

Techniques Used:

HSV color space conversion

cv2.inRange()

np.count_nonzero()

Percentage-based danger calculation

4. Night Vision Booster (Brightness Enhancement)

Enhances low-light images efficiently without pixel-level loops.

Techniques Used:

Vectorized brightness increase

np.clip() to prevent overflow

Data type conversion to uint8

Outcome:
Improved visibility while maintaining valid pixel ranges.

5. Motion Blur Simulator (Kernel Convolution)

Simulates high-speed drone motion blur using custom convolution.

Techniques Used:

Custom 5x5 NumPy kernel

Kernel normalization (sum = 1)

cv2.filter2D()

Outcome:
Horizontally blurred image simulating forward drone motion.