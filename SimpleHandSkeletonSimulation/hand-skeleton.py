import cv2
import mediapipe as mp
import numpy as np

# Initialize MediaPipe hands solution
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

def main():
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    # Configure MediaPipe hands
    with mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as hands:
        
        print("Hand Skeleton Detection is running...")
        print("Press 'q' to quit")
        
        while True:
            # Read frame from webcam
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame from webcam")
                break
            
            # Flip the image horizontally for a later selfie-view display
            frame = cv2.flip(frame, 1)
            
            # Convert the BGR image to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process the frame and detect hands
            results = hands.process(rgb_frame)
            
            # Draw hand landmarks and connections
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw hand skeleton
                    mp_drawing.draw_landmarks(
                        frame,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_drawing_styles.get_default_hand_landmarks_style(),
                        mp_drawing_styles.get_default_hand_connections_style()
                    )
                    
                    # Optionally, you can access individual landmark coordinates
                    # for landmark in hand_landmarks.landmark:
                    #     x = int(landmark.x * frame.shape[1])
                    #     y = int(landmark.y * frame.shape[0])
                    #     cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
            
            # Add text overlay
            cv2.putText(frame, f"Hands detected: {len(results.multi_hand_landmarks) if results.multi_hand_landmarks else 0}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, "Press 'q' to quit", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Display the frame
            cv2.imshow('Hand Skeleton Detection', frame)
            
            # Check for quit key
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    # Clean up
    cap.release()
    cv2.destroyAllWindows()
    print("Hand Skeleton Detection stopped.")

if __name__ == "__main__":
    main()