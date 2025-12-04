StrikeBot – Autonomous Marble-Playing Robot

Abstract
StrikeBot is a vision-guided robotic platform designed to modernize the traditional Indian marble game by integrating real-time computer vision with embedded actuation. Built on a Raspberry Pi and powered by OpenCV, the system identifies marbles in a defined play area and performs autonomous strikes using a controlled mechanical setup. By analyzing visual input, calculating strike trajectories, and activating a motor-driven striker, StrikeBot recreates human-like gameplay with consistency and precision.
The project demonstrates how robotics, perception, and embedded systems can merge to enhance cultural experiences while supporting academic exploration. Its modular design allows future expansion into gesture-based interaction, gameplay personalization, adaptive models, and multi-robot modes, serving as a scalable platform for education, experimentation, and applied research.

Features
• Real-time marble detection using OpenCV
• Autonomous strike mechanism powered by servo motors and high-torque motors
• Raspberry Pi–based embedded control with Python
• Zone-based scoring system for multiple gameplay modes
• Dynamic decision-making using computer vision feedback
• Modular hardware layout supporting upgrades and extensions

Introduction
StrikeBot reimagines the traditional marble game by augmenting it with automation, perception, and intelligent control. As manual gameplay often suffers from inconsistencies in timing and precision, the project aims to demonstrate how robotics can preserve the spirit of the game while improving accuracy and interactivity.
The system combines camera-based detection with embedded actuation to autonomously identify a marble’s location, decide on a strike angle, and deliver a controlled shot. Real-time processing ensures responsiveness without human intervention, creating a seamless blend of tradition and technology.

Problem Statement
Conventional marble play depends entirely on manual dexterity, which limits precision, consistency, and adaptability. There is a need for an automated platform capable of:
• Performing accurate and repeatable strikes
• Detecting marble positions under real-world lighting and surface variations
• Supporting interactive gameplay without requiring human precision
• Delivering a scalable, low-cost robotics solution that encourages experimentation
StrikeBot addresses these limitations by combining object detection with autonomous mechanical control.

Literature Review Summary
Studies across computer vision show the evolution from classical techniques toward deep learning–based detection. Key observations include:
• OpenCV pre-processing significantly improves detection robustness
• Single-shot detectors enable real-time inference on constrained hardware
• Lightweight CNNs outperform traditional methods in complex scenes
• Many existing solutions assume ideal lighting, creating a gap for real-world robotics
• Embedded platforms require efficiency-focused models rather than heavy AI pipelines
StrikeBot adopts a hybrid approach, using classical CV for speed and lightweight CNNs where needed for improved recognition.

Research Gap
From reviewed work, the main gaps identified were:
• Limited reliability under dynamic or cluttered environments
• Heavy dependence on GPU-based detectors unsuitable for embedded systems
• Limited exploration of coupling object detection with mechanical actuation
• Lack of temporal consistency and motion-aware tracking in many pipelines
StrikeBot aims to bridge these gaps by delivering real-time performance on low-power hardware with deliberate mechanical integration.
Methodology
Problem Definition
Reliable object detection and mechanical control on a resource-limited embedded device remains challenging. StrikeBot aims to detect marbles accurately and coordinate robotic motion without relying on computationally expensive models.

Proposed Solution
The solution integrates:
• OpenCV-based pre-processing
• Lightweight recognition using MobileNet or YOLO-Tiny (optional)
• Real-time contour analysis
• Autonomous strike planning
• Embedded control through GPIO and servo motors
This hybrid design ensures responsiveness and reliability during gameplay.

System Overview
Block Diagram Summary
The StrikeBot pipeline includes:
• System initialization of the Raspberry Pi, camera, motors
• User configuration (game mode, difficulty, first turn)
• Real-time frame capture and pre-processing
• Marble detection and position estimation
• Zone-based scoring or target evaluation
• Turn-based logic flow
• Final winner declaration
Both Game Mode 1 (score-based) and Game Mode 2 (target-based) follow these core steps with different win conditions.

Working of the System
Object Detection via OpenCV
The robot uses classical image processing for lightweight detection:
• Frame capture
• Grayscale conversion
• Gaussian blur
• Adaptive or binary thresholding
• Morphological filtering
• Contour detection
• Centroid calculation
This approach avoids training data and performs consistently on Raspberry Pi.

Game Logic and Scoring
The detected marble position maps to predefined zones:
• Game 1 assigns points based on landing zone
• Game 2 checks for target hits
The system maintains turn order, updates scores, and determines game completion.

Zone Mapping
The playfield is divided into concentric scoring regions:
• Inner circle = highest score
• Middle and outer zones = lower scores
• Outside all zones = miss
This provides consistent and fair scoring feedback.

Components
Software
• Raspberry Pi OS – Operating system for development and hardware control
• Python – Primary programming language for logic and control
• RPi.GPIO – Library for controlling servos and motors
Hardware
• Raspberry Pi
• High-torque motors
• DC motor
• L298N motor driver
• Servo motors
• 5200 mAh rechargeable battery
• Raspberry Pi Camera Module
• XL4015 voltage regulator module
Each component contributes to motion, sensing, or computing.
Results

Testing showed:
• Stable mechanical design with reliable strike delivery
• Consistent ball tracking under varied lighting
• Calculated launch speed of approximately 1.38 m/s
• Required rotational speed of ~176 RPM
• Torque requirement of ~0.0388 N·m, validating motor selection
The assembled prototype successfully demonstrated autonomous marble detection, alignment, and striking.

Conclusion
StrikeBot successfully integrates computer vision, mechanical design, and embedded control into an automated marble-playing robot. The system performs reliably under varied conditions, demonstrating consistency in detection, pickup, and shooting. Its modular approach allows rapid iteration and makes it suitable for research, education, and extended robotics applications.

Future Scope
StrikeBot can evolve through:
• Deep learning–enhanced targeting
• Multi-sensor fusion for obstacle detection and navigation
• SLAM-based autonomous movement
• Modular components for research kits
• Energy-efficient power systems and battery management
• Multiplayer or multi-robot gameplay
• Predictive strike planning with machine learning
These improvements can transform StrikeBot into a versatile, multi-domain robotics platform.

References
A curated academic reference list summarizing foundational work in computer vision, deep learning, embedded systems, and real time detection supports this project’s methodology.

https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf

https://github.com/raspberrypi/picamera2/blob/main/examples/opencv_face_detect.py# StrikeBot-Autonomous-Marble-Playing-Robot
