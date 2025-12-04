#!/usr/bin/python3

# Capture a JPEG while still running in the preview mode. When you
# capture to a file, the return value is the metadata for that image.


destination = "test.jpg"

import time
import cv2
import numpy as np

from picamera2 import Picamera2, Preview


circles = None
image = None

def captureImage():
	picam2 = Picamera2()
	preview_config = picam2.create_preview_configuration(main={"size": (800, 600)})
	picam2.configure(preview_config)
	picam2.start()
	time.sleep(2)
	metadata = picam2.capture_file(destination)
	picam2.close()

def detectCircles():
	# Load the image
	image = cv2.imread(destination)
	if image is None:
		print("Error: Image not found.")
		exit()

	# Convert the image to grayscale
	gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

	# Apply a Gaussian blur to reduce noise
	blurred = cv2.GaussianBlur(gray, (15, 15), 0)

	# Detect circles using HoughCircles
	circles = cv2.HoughCircles(
		blurred,
		cv2.HOUGH_GRADIENT, dp=1.2, minDist=30,
		param1=50, param2=30, minRadius=10, maxRadius=100
	)

	result = circles

	# If we find any circles, we will process and display them
	if circles is not None:
		circles = np.round(circles[0, :]).astype("int")
		
		for (x, y, r) in circles:
			#Color detection logic based on highest intensity at center
			b,g,r = image[y,x]
			if r > g and r > b:
				color = 'red'
			elif b > r and b > g:
				color = 'blue'
			elif g > r and g > b:
				color = 'green'
			else:
				color = 'unknown'
			print(f"Circle detected at position: ({x}, {y}) with radius {r} with color {color}")
			
			# Draw the circle in the output image
			cv2.circle(image, (x, y), r, (0, 255, 0), 4)
			# Draw the center of the circle
			cv2.circle(image, (x, y), 2, (0, 0, 255), 5)
			# Write color onto detectRegion
			cv2.putText(image, color, (x,y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
			
		# Save or display the output image
		cv2.imwrite("output_circles.jpg", image)
	else:
		print("No circles were detected.")
		
				

#(x y r) format in array
#print(circles)

captureImage()
detectCircles()