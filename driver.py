import cv2
import numpy as np
import dlib
import time
import threading
import pygame
from scipy.spatial import distance as dist
from imutils import face_utils
import math

class DriverDistractionDetector:
    def __init__(self):
        # Initialize pygame for alarm sound
        pygame.mixer.init()
        
        # Load face detector and landmark predictor
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
        
        # Eye aspect ratio threshold for drowsiness detection
        self.EAR_THRESHOLD = 0.25
        self.EAR_CONSECUTIVE_FRAMES = 20
        
        # Head pose thresholds
        self.HEAD_POSE_THRESHOLD = 25  # degrees
        
        # Distraction detection variables
        self.distraction_counter = 0
        self.distraction_start_time = None
        self.is_distracted = False
        self.alarm_playing = False
        
        # Timer variables
        self.timer_active = False
        self.timer_start_time = None
        self.timer_duration = 10  # seconds
        
        # Camera
        self.cap = cv2.VideoCapture(0)
        
        # Create alarm sound (sine wave)
        self.create_alarm_sound()
    
    def create_alarm_sound(self):
        """Create an alarm sound using pygame"""
        sample_rate = 22050
        duration = 0.5  # seconds
        frequency = 800  # Hz
        
        frames = int(duration * sample_rate)
        arr = np.zeros((frames, 2))
        
        for i in range(frames):
            wave = 0.5 * np.sin(2 * np.pi * frequency * i / sample_rate)
            arr[i] = [wave, wave]
        
        sound = pygame.sndarray.make_sound((arr * 32767).astype(np.int16))
        self.alarm_sound = sound
    
    def play_alarm(self):
        """Play alarm sound in a loop"""
        while self.alarm_playing:
            self.alarm_sound.play()
            time.sleep(0.6)
    
    def calculate_ear(self, eye):
        """Calculate Eye Aspect Ratio"""
        # Vertical eye landmarks
        A = dist.euclidean(eye[1], eye[5])
        B = dist.euclidean(eye[2], eye[4])
        # Horizontal eye landmarks
        C = dist.euclidean(eye[0], eye[3])
        
        # Calculate EAR
        ear = (A + B) / (2.0 * C)
        return ear
    
    def get_head_pose(self, shape, frame_width, frame_height):
        """Calculate head pose angles"""
        # 3D model points
        model_points = np.array([
            (0.0, 0.0, 0.0),             # Nose tip
            (0.0, -330.0, -65.0),        # Chin
            (-225.0, 170.0, -135.0),     # Left eye left corner
            (225.0, 170.0, -135.0),      # Right eye right corner
            (-150.0, -150.0, -125.0),    # Left Mouth corner
            (150.0, -150.0, -125.0)      # Right mouth corner
        ])
        
        # 2D image points
        image_points = np.array([
            (shape[30][0], shape[30][1]),     # Nose tip
            (shape[8][0], shape[8][1]),       # Chin
            (shape[36][0], shape[36][1]),     # Left eye left corner
            (shape[45][0], shape[45][1]),     # Right eye right corner
            (shape[48][0], shape[48][1]),     # Left Mouth corner
            (shape[54][0], shape[54][1])      # Right mouth corner
        ], dtype="double")
        
        # Camera internals
        focal_length = frame_width
        center = (frame_width/2, frame_height/2)
        camera_matrix = np.array([
            [focal_length, 0, center[0]],
            [0, focal_length, center[1]],
            [0, 0, 1]
        ], dtype="double")
        
        dist_coeffs = np.zeros((4,1))
        
        # Solve PnP
        (success, rotation_vector, translation_vector) = cv2.solvePnP(
            model_points, image_points, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE)
        
        # Convert rotation vector to rotation matrix
        (rotation_matrix, jacobian) = cv2.Rodrigues(rotation_vector)
        
        # Calculate angles
        angles = cv2.RQDecomp3x3(rotation_matrix)[0]
        
        return angles[0], angles[1], angles[2]  # pitch, yaw, roll
    
    def is_looking_away(self, pitch, yaw, roll):
        """Determine if driver is looking away based on head pose"""
        return (abs(yaw) > self.HEAD_POSE_THRESHOLD or 
                abs(pitch) > self.HEAD_POSE_THRESHOLD or 
                abs(roll) > self.HEAD_POSE_THRESHOLD)
    
    def start_distraction_timer(self):
        """Start the 10-second distraction timer"""
        if not self.timer_active:
            self.timer_active = True
            self.timer_start_time = time.time()
    
    def stop_distraction_timer(self):
        """Stop the distraction timer"""
        self.timer_active = False
        self.timer_start_time = None
    
    def start_alarm(self):
        """Start playing the alarm"""
        if not self.alarm_playing:
            self.alarm_playing = True
            alarm_thread = threading.Thread(target=self.play_alarm)
            alarm_thread.daemon = True
            alarm_thread.start()
    
    def stop_alarm(self):
        """Stop playing the alarm"""
        self.alarm_playing = False
    
    def draw_timer(self, frame, remaining_time):
        """Draw countdown timer on frame"""
        timer_text = f"DISTRACTED! {remaining_time:.1f}s"
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1.5
        color = (0, 0, 255)  # Red
        thickness = 3
        
        # Get text size
        text_size = cv2.getTextSize(timer_text, font, font_scale, thickness)[0]
        
        # Calculate position (center of frame)
        x = (frame.shape[1] - text_size[0]) // 2
        y = 100
        
        # Draw background rectangle
        cv2.rectangle(frame, (x-10, y-40), (x+text_size[0]+10, y+10), (0, 0, 0), -1)
        
        # Draw text
        cv2.putText(frame, timer_text, (x, y), font, font_scale, color, thickness)
    
    def run(self):
        """Main detection loop"""
        print("Driver Distraction Detection System Started")
        print("Press 'q' to quit")
        
        frame_counter = 0
        drowsy_counter = 0
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)  # Mirror the frame
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            height, width = frame.shape[:2]
            
            # Detect faces
            faces = self.detector(gray)
            
            current_distracted = False
            
            for face in faces:
                # Get facial landmarks
                shape = self.predictor(gray, face)
                shape = face_utils.shape_to_np(shape)
                
                # Extract eye coordinates
                leftEye = shape[face_utils.FACIAL_LANDMARKS_IDXS["left_eye"][0]:
                              face_utils.FACIAL_LANDMARKS_IDXS["left_eye"][1]]
                rightEye = shape[face_utils.FACIAL_LANDMARKS_IDXS["right_eye"][0]:
                               face_utils.FACIAL_LANDMARKS_IDXS["right_eye"][1]]
                
                # Calculate EAR for both eyes
                leftEAR = self.calculate_ear(leftEye)
                rightEAR = self.calculate_ear(rightEye)
                ear = (leftEAR + rightEAR) / 2.0
                
                # Get head pose
                try:
                    pitch, yaw, roll = self.get_head_pose(shape, width, height)
                    looking_away = self.is_looking_away(pitch, yaw, roll)
                except:
                    looking_away = False
                    pitch = yaw = roll = 0
                
                # Check for drowsiness (closed eyes)
                if ear < self.EAR_THRESHOLD:
                    drowsy_counter += 1
                    if drowsy_counter >= self.EAR_CONSECUTIVE_FRAMES:
                        current_distracted = True
                        cv2.putText(frame, "DROWSY!", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                                  1, (0, 0, 255), 2)
                else:
                    drowsy_counter = 0
                
                # Check for looking away
                if looking_away:
                    current_distracted = True
                    cv2.putText(frame, "LOOKING AWAY!", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 
                              1, (0, 0, 255), 2)
                
                # Draw face rectangle and landmarks
                (x, y, w, h) = face_utils.rect_to_bb(face)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # Draw eye contours
                cv2.drawContours(frame, [cv2.convexHull(leftEye)], -1, (0, 255, 0), 1)
                cv2.drawContours(frame, [cv2.convexHull(rightEye)], -1, (0, 255, 0), 1)
                
                # Display information
                cv2.putText(frame, f"EAR: {ear:.2f}", (10, height - 60), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                cv2.putText(frame, f"Head: P:{pitch:.1f} Y:{yaw:.1f} R:{roll:.1f}", 
                          (10, height - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Handle distraction state
            if current_distracted:
                if not self.is_distracted:
                    # Just became distracted
                    self.is_distracted = True
                    self.start_distraction_timer()
                
                # Check if timer has expired
                if self.timer_active:
                    elapsed_time = time.time() - self.timer_start_time
                    remaining_time = self.timer_duration - elapsed_time
                    
                    if remaining_time > 0:
                        # Draw countdown timer
                        self.draw_timer(frame, remaining_time)
                    else:
                        # Timer expired, start alarm
                        self.start_alarm()
                        cv2.putText(frame, "ALARM ACTIVATED!", (10, 150), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)
            else:
                # Not distracted
                if self.is_distracted:
                    # Just became focused
                    self.is_distracted = False
                    self.stop_distraction_timer()
                    self.stop_alarm()
                
                cv2.putText(frame, "FOCUSED", (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 
                          1, (0, 255, 0), 2)
            
            # Display status
            status_color = (0, 0, 255) if current_distracted else (0, 255, 0)
            status_text = "DISTRACTED" if current_distracted else "FOCUSED"
            cv2.putText(frame, f"Status: {status_text}", (width - 300, 30), 
                      cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
            
            # Show frame
            cv2.imshow('Driver Distraction Detection', frame)
            
            # Break on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            
            frame_counter += 1
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        self.stop_alarm()
        pygame.mixer.quit()

def main():
    try:
        detector = DriverDistractionDetector()
        detector.run()
    except FileNotFoundError:
        print("Error: 'shape_predictor_68_face_landmarks.dat' file not found!")
        print("Please download it from: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2")
        print("Extract and place it in the same directory as this script.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()