# Hand Skeleton Simulation

A real-time hand skeleton detection application using Python, OpenCV, and MediaPipe.

## Requirements

- **Python**: Version >= 3.8
- **Webcam**: Built-in or external camera
- **Dependencies**:
  - OpenCV (`opencv-python`)
  - MediaPipe (`mediapipe`)

## Installation

### 1. Install Dependencies

#### Using pip:

```bash
pip install opencv-python mediapipe
```

#### Using conda:

```bash
# OpenCV
conda install -c conda-forge opencv

# MediaPipe (use pip as it's not available in conda repositories)
pip install mediapipe
```

### 2. Clone or Download the Code

Save the `hand-skeleton.py` file to your desired directory.

## Usage

1. **Run the script** (choose one method):

   **Method 1 - Using the batch file (Easiest)**:

   ```cmd
   run-hand-skeleton.bat
   ```

   **Method 2 - Using conda directly**:

   ```cmd
   C:/Users/fatha/anaconda3/Scripts/conda.exe run -p C:\Users\fatha\anaconda3 --no-capture-output python hand-skeleton.py
   ```

   **Method 3 - If using regular Python (requires packages installed in that environment)**:

   ```cmd
   python hand-skeleton.py
   ```

2. **Using the application**:
   - A window will open showing your webcam feed
   - Place your hand(s) in front of the camera
   - The application will detect and draw hand skeletons with:
     - **Landmarks**: Key points on your hand (joints, fingertips, etc.)
     - **Connections**: Lines connecting the landmarks to form the skeleton
   - The top-left corner shows the number of hands currently detected
   - Press 'q' to quit the application

## Features

- **Real-time detection**: Processes webcam feed in real-time
- **Multi-hand support**: Can detect up to 2 hands simultaneously
- **Hand skeleton visualization**: Shows complete hand structure with landmarks and connections
- **Confidence thresholds**: Adjustable detection and tracking confidence levels
- **Mirrored display**: Horizontally flipped view for natural interaction

## Technical Details

### MediaPipe Configuration

- `max_num_hands=2`: Detects up to 2 hands
- `min_detection_confidence=0.5`: Minimum confidence for initial detection
- `min_tracking_confidence=0.5`: Minimum confidence for tracking across frames

### Hand Landmarks

MediaPipe detects 21 hand landmarks:

- **Wrist**: 1 point
- **Thumb**: 4 points
- **Index finger**: 4 points
- **Middle finger**: 4 points
- **Ring finger**: 4 points
- **Pinky finger**: 4 points

## Troubleshooting

### Common Issues

1. **"Failed to grab frame from webcam"**

   - Check if your webcam is connected and not being used by another application
   - Try changing the camera index: `cv2.VideoCapture(1)` instead of `cv2.VideoCapture(0)`

2. **Import errors**

   - Ensure all dependencies are installed in the correct Python environment
   - Try reinstalling: `pip install --upgrade opencv-python mediapipe`

3. **Poor detection performance**
   - Ensure good lighting conditions
   - Keep hands clearly visible and not too far from the camera
   - Adjust confidence thresholds in the code if needed

### Performance Tips

- **Good lighting**: Ensure your hands are well-lit
- **Clear background**: Contrasting background helps with detection
- **Steady hands**: Reduce motion blur for better tracking
- **Proper distance**: Keep hands 1-3 feet from the camera

## Code Structure

```
hand-skeleton.py
├── Import libraries (cv2, mediapipe, numpy)
├── Initialize MediaPipe hands solution
├── Main function
│   ├── Initialize webcam
│   ├── Configure MediaPipe hands
│   ├── Main processing loop
│   │   ├── Read frame from webcam
│   │   ├── Process frame for hand detection
│   │   ├── Draw hand landmarks and connections
│   │   └── Display results
│   └── Cleanup resources
```

## Extension Ideas

- Save detected hand poses to files
- Add gesture recognition
- Record video with hand skeleton overlay
- Create a hand pose classifier
- Add multiple camera support
- Implement hand tracking metrics

## License

This project is for educational purposes. MediaPipe is licensed under Apache License 2.0.
