import cv2
import time
from PyQt6.QtCore import QThread, pyqtSignal

class VideoThread(QThread):
    change_pixmap_signal = pyqtSignal(object, int)  # Signal with frame and camera id
    connection_status_signal = pyqtSignal(str)  # Signal for connection status updates

    def __init__(self, rtsp_url, camera_id):
        super().__init__()
        self.rtsp_url = rtsp_url
        self.camera_id = camera_id
        self._run_flag = True
        self.cap = None

    def run(self):
        self.connection_status_signal.emit(f"Connecting to Camera {self.camera_id}...")
        reconnect_delay = 0.1  # Start with minimal delay for faster initial connection
        
        while self._run_flag:
            try:
                # Use FFMPEG backend for faster RTSP setup and set tight timeouts
                self.cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)
                
                # Set additional properties to speed up connection
                self.cap.set(cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 1000)  # Reduce timeout to 1 second for faster failover
                self.cap.set(cv2.CAP_PROP_READ_TIMEOUT_MSEC, 1000)  # Reduce timeout to 1 second
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer to minimize latency
                
                # Additional optimization flags for faster connection
                self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
                
                # Set RTSP-specific properties for faster connection
                self.cap.set(cv2.CAP_PROP_FPS, 30)
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                
                if not self.cap.isOpened():
                    raise Exception("Failed to open video capture")
                    
                # Immediately try to read first frame to verify connection
                ret, first_frame = self.cap.read()
                if ret:
                    self.change_pixmap_signal.emit(first_frame, self.camera_id)
                    self.connection_status_signal.emit(f"Successfully connected to Camera {self.camera_id}")
                    reconnect_delay = 0.1  # Keep minimal delay after successful connection
                else:
                    # If first frame read fails, try a few more times before giving up
                    for attempt in range(3):
                        if not self._run_flag:
                            break
                        time.sleep(0.2)
                        ret, first_frame = self.cap.read()
                        if ret:
                            self.change_pixmap_signal.emit(first_frame, self.camera_id)
                            self.connection_status_signal.emit(f"Successfully connected to Camera {self.camera_id}")
                            reconnect_delay = 0.1
                            break
                    else:
                        # If all attempts failed, raise exception to reconnect
                        raise Exception("Failed to read initial frame from camera")
                
                while self._run_flag:
                    ret, cv_img = self.cap.read()
                    if ret:
                        self.change_pixmap_signal.emit(cv_img, self.camera_id)
                    else:
                        self.connection_status_signal.emit(f"Lost connection to Camera {self.camera_id}")
                        break  # Break inner loop to trigger reconnection
                        
            except Exception as e:
                error_msg = f"Error with Camera {self.camera_id}: {str(e)}"
                print(error_msg)
                self.connection_status_signal.emit(error_msg)
                
            finally:
                if self.cap is not None:
                    try:
                        self.cap.release()
                        self.cap = None
                    except:
                        pass
                        
            # Wait before attempting to reconnect, but check _run_flag regularly
            if self._run_flag:
                self.connection_status_signal.emit(f"Reconnecting to Camera {self.camera_id} in {reconnect_delay} seconds...")
                # Sleep in small steps so we can still react quickly to stop flag
                slept = 0.0
                step = 0.05  # Reduce step for more responsive stop
                while self._run_flag and slept < reconnect_delay:
                    time.sleep(step)
                    slept += step
                # Keep delay minimal for fast reconnection
                reconnect_delay = 0.1  # Always keep minimal delay for instant reconnection
                
        self.connection_status_signal.emit(f"Disconnected from Camera {self.camera_id}")

    def stop(self):
        self._run_flag = False
        # Release the capture if it exists to stop any blocking operations
        if self.cap is not None:
            try:
                self.cap.release()
                self.cap = None
            except:
                pass
        # Don't wait synchronously to avoid blocking UI, let the thread finish naturally
        # Just signal it to stop and return immediately