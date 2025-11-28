print("=== Real-Time ML Application Deployment Guide ===\n")

deployment_guide = """
DEPLOYMENT OPTIONS FOR REAL-TIME ML APPLICATIONS
================================================

1. LOCAL DEPLOYMENT (Laptop/Desktop)
   - Best for: Development and testing
   - Requirements: Python 3.7+, OpenCV, NumPy
   - Steps:
     a) Install dependencies: pip3 install opencv-python numpy
     b) Test with webcam: python3 drowsiness_detection.py
     c) Monitor performance: FPS should be > 15
   
2. EDGE DEVICE DEPLOYMENT (Raspberry Pi)
   - Best for: IoT applications, embedded systems
   - Requirements: Raspberry Pi 4, Camera Module
   - Steps:
     a) Install Raspberry Pi OS
     b) Install dependencies: sudo apt install python3-opencv
     c) Optimize model: Use smaller cascade files
     d) Set camera resolution: 640x480 for better FPS
     e) Auto-start: Add script to /etc/rc.local
   
3. CLOUD DEPLOYMENT (AWS/Azure/GCP)
   - Best for: Scalable applications, multiple streams
   - Requirements: Cloud account, Docker
   - Steps:
     a) Containerize: Create Dockerfile
     b) Upload to cloud: Use container registry
     c) Deploy: Use compute instances or serverless
     d) Stream video: Use RTSP or WebRTC
   
4. MOBILE DEPLOYMENT (Android/iOS)
   - Best for: Smartphone applications
   - Requirements: TensorFlow Lite, Mobile SDK
   - Steps:
     a) Convert model to TFLite format
     b) Use Android Studio or Xcode
     c) Integrate camera API
     d) Optimize for battery life

PERFORMANCE OPTIMIZATION TIPS
==============================
- Reduce frame resolution (e.g., 640x480 instead of 1920x1080)
- Process every Nth frame (skip frames)
- Use GPU acceleration if available
- Quantize models (INT8 instead of FP32)
- Use efficient cascade files
- Implement multi-threading

TESTING CHECKLIST
=================
□ Camera access works
□ Face detection accuracy > 90%
□ FPS > 15 for real-time feel
□ Memory usage < 500MB
□ No crashes after 1 hour runtime
□ Alerts trigger correctly
□ Audio feedback works (if applicable)

COMMON ISSUES & SOLUTIONS
==========================
Issue: Low FPS
Solution: Reduce resolution, skip frames, optimize cascade parameters

Issue: High false positives
Solution: Increase minNeighbors, adjust scaleFactor

Issue: Camera not detected
Solution: Check device permissions, try different camera index

Issue: High CPU usage
Solution: Limit FPS to 30, use hardware acceleration
"""

print(deployment_guide)

print("\nSample deployment commands:")
print("=" * 50)
print("\nLocal testing:")
print("  python3 lab14/exercise1_optimized_inference.py")
print("\nDocker deployment:")
print("  docker build -t face-detection .")
print("  docker run --device=/dev/video0 face-detection")
print("\nSystemd service (Linux):")
print("  sudo systemctl enable face-detection.service")
print("  sudo systemctl start face-detection.service")
