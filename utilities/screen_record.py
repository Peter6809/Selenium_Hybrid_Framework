import os
import cv2
import numpy as np
import pyautogui
import threading
import sys
from datetime import datetime


class ScreenRecorder:
    def __init__(self):
        """
        Author Name: Tejesh
        Method Name: __init__
        Method Description: Initializes the ScreenRecorder instance with default states for
                            recording status, filename, threading, and video writer.
        Parameters: None
        Return Type: None
        """
        self.recording = False
        self.temp_filename = ""
        self.thread = None
        self.out = None

    def start(self, test_name):
        """
        Author Name: Tejesh
        Method Name: start
        Method Description: Begins screen recording in a background thread using OpenCV and
                            pyautogui, saving to a temporary AVI file.
        Parameters: test_name (str): The name of the test case to label the recording.
        Return Type: None
        """
        self.recording = True
        self.temp_filename = f"temp_{test_name}.avi"

        screen_size = tuple(pyautogui.size())
        fourcc = cv2.VideoWriter_fourcc(*"XVID")
        self.out = cv2.VideoWriter(self.temp_filename, fourcc, 10.0, screen_size)

        def record_loop():
            while self.recording:
                img = pyautogui.screenshot()
                frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
                self.out.write(frame)
            self.out.release()

        self.thread = threading.Thread(target=record_loop, daemon=True)
        self.thread.start()
        print(f"\n[RECORDER] Started: {test_name}")

    def stop(self, test_name, is_failed):
        """
        Author Name: Tejesh
        Method Name: stop
        Method Description: Stops the recording thread and moves the temporary video file
                            to a specific 'passed' or 'failed' subfolder based on the result.
        Parameters: test_name (str): The name of the test case.
                    is_failed (bool): A flag indicating if the test failed (True) or passed (False).
        Return Type: None
        """
        self.recording = False
        if self.thread:
            self.thread.join()

        status = "failed" if is_failed else "passed"

        target_dir = os.path.join("ScreenRecord", status)
        os.makedirs(target_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        final_path = os.path.join(target_dir, f"{test_name}_{timestamp}.avi")

        if os.path.exists(self.temp_filename):
            os.replace(self.temp_filename, final_path)
            print(f"[RECORDER] {status.upper()} video saved to: {final_path}")
