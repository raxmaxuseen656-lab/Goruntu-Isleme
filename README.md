# Goruntu-Isleme

Lesson 1 – Seven-Color Circle Drawing Using Python Turtle

1. Introduction

This project demonstrates how to create a colorful circular design using Python’s Turtle Graphics library. The program draws a circle divided into seven different colors representing the colors of the rainbow.

2. Objectives

* Learn basic Python graphics programming.
* Understand loops and lists.
* Use mathematical calculations to draw geometric shapes.
* Practice working with angles and coordinates.

3. Libraries Used

* turtle: For drawing graphics.
* math: For mathematical and trigonometric calculations.

4. Implementation

The program uses a list of seven colors and divides a circular shape into seven sections. A loop calculates the angles and draws each colored section.

5. Expected Output

A circular design containing seven different colors on a white background.

6. Conclusion

This exercise demonstrates the use of Python loops, mathematical functions, and graphical drawing techniques.

⸻

Lesson 3 – Region of Interest (ROI) and Image Transformations

1. Introduction

This lesson focuses on selecting a specific area of an image, known as the Region of Interest (ROI), and applying different image transformations.

2. Objectives

* Understand Region of Interest (ROI).
* Learn image cropping and resizing.
* Apply image rotation.
* Perform digital zoom.
* Understand image coordinates.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program loads an image and selects a specific rectangular region using coordinates. It then applies transformations such as cropping, rotation, and digital zoom.

5. Expected Output

A comparison of the original image, selected ROI, rotated image, and zoomed image.

6. Conclusion

ROI selection and image transformations are important techniques in computer vision because they allow specific image regions to be analyzed and processed.

⸻

Lesson 4 – Image Arithmetic and Watermarking

1. Introduction

This lesson explores arithmetic operations on digital images and demonstrates how to add a watermark to an image.

2. Objectives

* Understand image addition and subtraction.
* Learn pixel intensity operations.
* Understand the difference between NumPy arithmetic and OpenCV arithmetic.
* Create and apply image watermarks.

3. Libraries Used

* OpenCV
* NumPy
* OS

4. Implementation

The program compares arithmetic operations using NumPy and OpenCV. It also generates a watermark layer and combines it with the original image.

OpenCV functions such as cv2.add() and cv2.addWeighted() are used to perform image operations and blending.

5. Expected Output

Images displaying arithmetic changes and a final image containing a watermark.

6. Conclusion

Image arithmetic is an important foundation of digital image processing. Watermarking is useful for image identification and protection.

⸻

Lesson 5 – Canny Edge Detection and Video Processing

1. Introduction

This lesson demonstrates edge detection in video using the Canny algorithm. It identifies important boundaries and visual structures in video frames.

2. Objectives

* Understand edge detection.
* Learn grayscale conversion.
* Apply Gaussian Blur.
* Use the Canny edge detection algorithm.
* Process and save video frames.

3. Libraries Used

* OpenCV
* NumPy
* OS

4. Implementation

The program converts video frames into grayscale images, applies Gaussian smoothing, and detects edges using the Canny algorithm. The detected edges are combined with the original video frame.

The processed frames are saved as a new video file.

5. Expected Output

A processed video showing detected edges highlighted in green.

6. Conclusion

Canny edge detection is an important computer vision technique used in object recognition, image analysis, and boundary detection.

⸻

Lesson 6 – Histogram Analysis

1. Introduction

This lesson focuses on analyzing image histograms to understand brightness, contrast, and pixel intensity distribution.

2. Objectives

* Understand image histograms.
* Analyze pixel intensity values.
* Calculate mean brightness.
* Examine image contrast.
* Compare different image conditions.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program generates and analyzes grayscale images with different brightness and contrast levels. It calculates histogram information and uses statistical measurements to evaluate image quality.

5. Expected Output

Histogram graphs and image comparisons showing dark, low-contrast, normal, and bright images.

6. Conclusion

Histogram analysis helps us understand image quality and select suitable enhancement methods.

⸻

Lesson 7 – Image Contrast Enhancement Techniques

1. Introduction

This lesson explores different techniques for improving image brightness and contrast using histogram-based methods.

2. Objectives

* Understand contrast enhancement.
* Learn histogram stretching.
* Apply histogram equalization.
* Understand CLAHE.
* Compare grayscale and color enhancement.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program applies several enhancement techniques, including normalization, histogram equalization, and Contrast Limited Adaptive Histogram Equalization (CLAHE).

For color images, the LAB color space is used to improve brightness while preserving color information.

5. Expected Output

A comparison of original and enhanced images using different contrast enhancement methods.

6. Conclusion

Contrast enhancement improves image visibility and makes important details easier to identify.

⸻

Lesson 8 – Real-Time Histogram Analysis

1. Introduction

This lesson demonstrates real-time histogram analysis using a webcam or video source. It allows users to observe changes in image brightness and contrast while the video is running.

2. Objectives

* Understand real-time image processing.
* Calculate image histograms.
* Analyze brightness and contrast.
* Work with video streams.
* Display histogram information dynamically.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program captures frames from a webcam or video file. Each frame is processed to calculate its histogram and display the results alongside the original image.

Different image enhancement modes can also be selected during operation.

5. Expected Output

A live video window displaying the camera image and its corresponding histogram.

6. Conclusion

Real-time histogram analysis is useful for monitoring image quality and understanding how lighting conditions affect digital images.

⸻

Lesson 9 – Gaussian and Salt-and-Pepper Noise

1. Introduction

This experiment demonstrates how different types of noise affect digital images.

2. Objectives

* Understand Gaussian noise.
* Understand salt-and-pepper noise.
* Learn how noise affects image quality.
* Compare clean and noisy images.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program generates Gaussian noise using random values from a normal distribution. It also introduces salt-and-pepper noise by randomly changing selected pixels to black or white.

5. Expected Output

A comparison of the original image, Gaussian noisy image, and salt-and-pepper noisy image.

6. Conclusion

Noise simulation helps us understand image degradation and prepares us to apply suitable noise reduction techniques.

⸻

Lesson 10 – Real-Time Noise Removal

1. Introduction

This lesson demonstrates real-time noise reduction using different image filtering techniques.

2. Objectives

* Understand image noise.
* Learn average filtering.
* Apply Gaussian filtering.
* Apply median filtering.
* Understand bilateral filtering.
* Compare image sharpness.

3. Libraries Used

* OpenCV
* NumPy
* Time

4. Implementation

The program captures live video and applies different filtering methods. Users can select between average, Gaussian, median, and bilateral filters using keyboard controls.

The program also compares the original and filtered images and measures sharpness using Laplacian variance.

5. Expected Output

Three side-by-side panels showing the original image, filtered image, and differences caused by filtering.

6. Conclusion

Image filtering is essential for reducing noise while maintaining important visual information.

⸻

Lesson 11 – Why Do We Blur Images Before Edge Detection?

1. Introduction

This lesson explains why image smoothing is important before applying edge detection algorithms.

2. Objectives

* Understand image noise.
* Learn Gaussian smoothing.
* Understand the Canny edge detector.
* Compare edge detection before and after blurring.
* Identify false edges caused by noise.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program generates a test image containing different geometric shapes and noise. It applies Canny edge detection directly to the noisy image and compares the result with edge detection after Gaussian blurring.

The number of detected edge pixels is also calculated.

5. Expected Output

A visual comparison showing how Gaussian blurring reduces unwanted edges before Canny processing.

6. Conclusion

Blurring helps reduce noise and improves edge detection accuracy by preventing unnecessary edges from being detected.

⸻

Lesson 12 – Adaptive Thresholding

1. Introduction

This lesson focuses on image thresholding techniques used to separate objects from their backgrounds.

2. Objectives

* Understand binary thresholding.
* Learn adaptive thresholding.
* Understand Otsu thresholding.
* Compare global and local thresholding.
* Analyze different thresholding parameters.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program compares fixed thresholding, Otsu thresholding, and adaptive thresholding. It also demonstrates Gaussian and mean adaptive thresholding methods.

Different parameters can be adjusted during real-time processing.

5. Expected Output

A comparison of the original image and the results obtained using different thresholding methods.

6. Conclusion

Adaptive thresholding is useful when images contain uneven lighting conditions because it calculates thresholds based on local image regions.

⸻

Lesson 13 – Morphological Image Processing

1. Introduction

This lesson introduces morphological operations used to clean binary images and improve object shapes.

2. Objectives

* Understand binary image masks.
* Learn morphological opening.
* Learn morphological closing.
* Understand noise removal.
* Detect holes and connected regions.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program creates a binary mask containing unwanted noise and holes. It applies morphological operations to remove small unwanted objects and improve the structure of the main object.

Contour hierarchy is also used to identify objects and holes.

5. Expected Output

A comparison of the original noisy mask and the cleaned mask after morphological processing.

6. Conclusion

Morphological operations are important for cleaning binary images and preparing them for object detection and analysis.

⸻

Lesson 14 – Color Masking and Morphological Operations

1. Introduction

This lesson demonstrates how to detect specific colors in real-time video using HSV color segmentation and morphological operations.

2. Objectives

* Understand RGB and HSV color spaces.
* Learn color thresholding.
* Create color masks.
* Apply morphological opening and closing.
* Remove unwanted noise from masks.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program captures video from a camera and converts frames into HSV color space. Trackbars allow users to adjust Hue, Saturation, and Value thresholds.

The resulting color mask is cleaned using morphological operations before being applied to the original image.

5. Expected Output

A live display showing the camera image, raw color mask, cleaned mask, and final detected color regions.

6. Conclusion

Color masking is useful for object segmentation, color recognition, and automated visual inspection.

⸻

Lesson 15 – Contour Detection, Bounding Boxes and Centroids

1. Introduction

This lesson focuses on detecting objects using contours and calculating their positions and dimensions.

2. Objectives

* Understand contour detection.
* Learn bounding box calculation.
* Calculate object centroids.
* Identify separate objects.
* Filter objects according to their area.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program converts images into grayscale, applies Gaussian smoothing, and creates a binary mask using thresholding.

Morphological operations remove unwanted noise. Contours are then detected and used to calculate bounding boxes and centroid coordinates.

5. Expected Output

An image showing detected objects with rectangular bounding boxes and center points.

6. Conclusion

Contour detection is an important technique in computer vision for identifying, measuring, and locating objects.

⸻

Lesson 16 – Object Tracking

1. Introduction

This lesson demonstrates object tracking across video frames. The system assigns unique identification numbers to detected objects and follows their movement.

2. Objectives

* Understand object tracking.
* Detect moving objects.
* Calculate object centroids.
* Assign unique object IDs.
* Track object movement across frames.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program uses a center-based tracking method. It calculates the center point of each detected object and compares its position with previously detected objects.

When a matching object is found, its existing ID is maintained. New objects receive new identification numbers.

5. Expected Output

A video showing detected objects with bounding boxes, tracking IDs, and movement information.

6. Conclusion

Object tracking is useful in traffic monitoring, surveillance, and automated video analysis.

⸻

Lesson 17 – Graphical User Interface for Image Processing

1. Introduction

This lesson develops a graphical user interface for controlling image processing operations through an interactive application.

2. Objectives

* Understand GUI development.
* Learn video and camera input.
* Control image processing parameters.
* Create interactive controls.
* Display real-time processing results.
* Save screenshots and processed videos.

3. Libraries Used

* OpenCV
* NumPy
* Tkinter
* CustomTkinter
* Pillow

4. Implementation

The program creates an interactive application where users can upload videos or start a live camera.

The interface includes controls for brightness, contrast, confidence threshold, playback speed, and region-of-interest selection. Users can also record processed videos and save screenshots.

5. Expected Output

A graphical application containing a control panel, live image display, processing settings, and analysis reports.

6. Conclusion

GUI development makes image processing systems easier to operate and demonstrates how computer vision algorithms can be integrated into practical applications.

⸻

Lesson 18 – KVKK Face Masking and Privacy Protection

1. Introduction

This lesson focuses on protecting personal privacy by detecting and masking faces in images and videos.

2. Objectives

* Understand face detection.
* Learn privacy protection techniques.
* Apply Gaussian blur.
* Apply mosaic effects.
* Mask detected facial regions.

3. Libraries Used

* OpenCV
* NumPy
* OS
* Time

4. Implementation

The program uses face detection to identify facial regions. It applies different anonymization methods, including blur, mosaic, and covering the detected regions.

The user can switch between masking methods while processing images or video.

5. Expected Output

An image or video in which detected faces are anonymized using different masking techniques.

6. Conclusion

Face masking is an important privacy protection technique in video surveillance, media processing, and personal data protection.

⸻

Lesson 19 – Water Surface Target Detection

1. Introduction

This lesson demonstrates target detection on water surfaces using image processing techniques.

2. Objectives

* Understand water surface analysis.
* Learn color-based segmentation.
* Detect moving objects.
* Analyze image contrast.
* Identify possible targets on water surfaces.

3. Libraries Used

* OpenCV
* NumPy

4. Implementation

The program improves image visibility using CLAHE and analyzes the water region using color information.

It separates the water surface from other regions and applies masking techniques to identify potential targets. Color and motion information can be combined to improve detection.

5. Expected Output

A processed video showing the water region, detected targets, and relevant detection masks.

6. Conclusion

Water surface target detection demonstrates how image processing can support environmental monitoring, surveillance, and automated visual analysis.

⸻

Lesson 20 – Autonomous Decision Support System

1. Introduction

This lesson develops an autonomous decision support system that analyzes detected objects and their movement to generate useful information.

2. Objectives

* Understand autonomous visual analysis.
* Learn object detection and tracking.
* Calculate object positions.
* Estimate distance and speed.
* Generate decision-related information.
* Save analysis results.

3. Libraries Used

* OpenCV
* NumPy
* JSON
* Math
* Collections

4. Implementation

The program detects and tracks objects across video frames. It assigns identification numbers to detected objects and calculates their movement.

Using calibration information, the system estimates distances and speeds. The results can be recorded in structured JSON format for further analysis.

5. Expected Output

A video display containing tracked objects, identification numbers, movement measurements, and analysis information.

6. Conclusion

Autonomous decision support systems demonstrate how computer vision can transform visual data into meaningful information for automated monitoring and decision-making.

⸻

Lesson 21 – Real-Time Object Detection Using YOLOv8

1. Introduction

This lesson introduces real-time object detection using the YOLOv8 deep learning model.

2. Objectives

* Understand deep learning-based object detection.
* Learn how YOLOv8 works.
* Detect objects in real-time video.
* Understand confidence scores.
* Identify traffic-related objects.
* Adjust detection sensitivity.

3. Libraries Used

* OpenCV
* NumPy
* Ultralytics YOLOv8
* PyTorch

4. Implementation

The program loads a pretrained YOLOv8 model and processes video frames from a camera or video source.

The model identifies objects and generates bounding boxes, class labels, and confidence scores. The system also allows users to adjust the confidence threshold and filter traffic-related object classes.

5. Expected Output

A real-time video display showing detected objects with bounding boxes, labels, and confidence scores.

6. Conclusion

YOLOv8 provides an effective approach to real-time object detection and has applications in traffic monitoring, surveillance, and intelligent transportation systems.

⸻

Lesson 22 – Real-Time Road Safety Analysis

1. Introduction

This lesson develops a real-time road safety analysis system using YOLO-based object detection and object tracking.

2. Objectives

* Understand intelligent traffic monitoring.
* Detect vehicles in real-time.
* Track vehicles across video frames.
* Identify different vehicle categories.
* Analyze traffic lane activity.
* Estimate traffic density.
* Generate traffic monitoring reports.

3. Libraries Used

* OpenCV
* NumPy
* Ultralytics YOLO
* PyTorch
* LAP
* JSON
* Collections

4. Implementation

The program uses a YOLO model to detect vehicles such as cars, motorcycles, buses, and trucks.

A tracking algorithm assigns unique IDs to vehicles and follows their movement. The system analyzes predefined road lanes, calculates vehicle activity, and estimates traffic density.

Performance information and traffic statistics can also be recorded in JSON format.

5. Expected Output

A real-time road monitoring display showing detected vehicles, tracking information, lane activity, traffic density, and performance statistics.

6. Conclusion

This project demonstrates how computer vision and deep learning can be combined to develop intelligent transportation systems and support road safety analysis.

⸻

General Project Information

Main Technologies

* Python
* OpenCV
* NumPy
* Computer Vision
* Image Processing
* Deep Learning
* YOLOv8

Overall Learning Outcomes

Through these 22 practical lessons, I developed knowledge and practical skills in image processing, image enhancement, noise reduction, object detection, object tracking, real-time video analysis, and computer vision applications.

Author

Roda Abokor

Electrical and Electronics Engineering Student

Repository

Goruntu-Isleme – Image Processing Projects
