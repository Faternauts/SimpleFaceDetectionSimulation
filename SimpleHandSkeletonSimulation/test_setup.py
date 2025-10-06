#!/usr/bin/env python3
"""
Simple test script to verify OpenCV and MediaPipe installation
"""

import sys

def test_opencv():
    try:
        import cv2
        print(f"✅ OpenCV version: {cv2.__version__}")
        return True
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False

def test_mediapipe():
    try:
        import mediapipe as mp
        print(f"✅ MediaPipe version: {mp.__version__}")
        return True
    except ImportError as e:
        print(f"❌ MediaPipe import failed: {e}")
        return False

def test_camera():
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"✅ Camera working - Frame size: {frame.shape}")
                cap.release()
                return True
            else:
                print("❌ Camera not returning frames")
                cap.release()
                return False
        else:
            print("❌ Camera not accessible")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False

def main():
    print("🔍 Testing Hand Skeleton Dependencies...")
    print("=" * 50)
    
    opencv_ok = test_opencv()
    mediapipe_ok = test_mediapipe()
    camera_ok = test_camera()
    
    print("=" * 50)
    if opencv_ok and mediapipe_ok and camera_ok:
        print("🎉 All tests passed! Ready to run hand-skeleton.py")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the installation.")
        return 1

if __name__ == "__main__":
    sys.exit(main())