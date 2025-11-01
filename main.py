from face_tracker.detector import FaceDetector
from face_tracker.tracker import FaceDirectionTracker
from face_tracker.serial_controller import SerialController
import cv2


def main():
    cap = cv2.VideoCapture(0)
    detector = FaceDetector()
    tracker = FaceDirectionTracker()
    serial_port = 'COM12'  # <-- CHANGE to your Arduino port if needed
    ser_ctrl = SerialController(port=serial_port, baudrate=9600)
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            faces = detector.detect(frame)
            if len(faces) > 0:
                (x, y, w, h) = faces[0]
                frame = tracker.track_and_draw(frame, (x, y, w, h))
                # Send direction to Arduino if needed
                if tracker.direction in ['LEFT', 'RIGHT', 'UP', 'DOWN', 'STILL']:
                    ser_ctrl.send_command(tracker.direction)
            else:
                tracker.reset()  # clear prev position if no face
                ser_ctrl.reset() # do not continue sending commands if lost track
            
            cv2.imshow('Face Direction Tracker', frame)
            if cv2.waitKey(1) & 0xFF == 27:  # ESC
                break
    finally:
        ser_ctrl.close()
        cap.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()

