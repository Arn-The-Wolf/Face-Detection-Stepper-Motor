import time
import cv2
from .utils import rect_center

class FaceDirectionTracker:
    def __init__(self):
        self.prev_center = None
        self.prev_time = None
        self.direction = "-"
        self.speed = 0.0
    
    def reset(self):
        self.prev_center = None
        self.prev_time = None
        self.direction = "-"
        self.speed = 0.0
    
    def track_and_draw(self, frame, rect):
        cx, cy = rect_center(rect)
        now = time.time()
        direction = self.direction
        speed = self.speed
        
        if self.prev_center is not None and self.prev_time is not None:
            dx = cx - self.prev_center[0]
            dy = cy - self.prev_center[1]
            dt = max(now - self.prev_time, 1e-3)
            if abs(dx) > abs(dy):
                if dx > 3:
                    direction = "RIGHT"
                elif dx < -3:
                    direction = "LEFT"
                else:
                    direction = "STILL"
                speed = abs(dx) / dt
            else:
                if dy > 3:
                    direction = "DOWN"
                elif dy < -3:
                    direction = "UP"
                else:
                    direction = "STILL"
                speed = abs(dy) / dt
        self.prev_center = (cx, cy)
        self.prev_time = now
        self.direction = direction
        self.speed = speed

        # Draw box & overlay text
        x, y, w, h = rect
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        txt = f"{direction} {speed:.0f} px/s"
        cv2.putText(frame, txt, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2)
        return frame

