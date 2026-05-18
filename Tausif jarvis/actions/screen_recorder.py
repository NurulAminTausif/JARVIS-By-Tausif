import threading
import time
from pathlib import Path

import cv2
import numpy as np
import pyautogui

_recording = False
_record_thread = None


def _record_screen(output_path: str, fps: int = 20):

    global _recording

    screen_size = pyautogui.size()

    fourcc = cv2.VideoWriter_fourcc(*"XVID")

    out = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        screen_size
    )

    while _recording:

        img = pyautogui.screenshot()

        frame = np.array(img)

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        out.write(frame)

        time.sleep(1 / fps)

    out.release()


def screen_recorder(parameters=None, player=None):

    global _recording
    global _record_thread

    params = parameters or {}

    action = params.get("action", "start").lower()

    output = params.get(
        "output",
        str(Path.home() / "Desktop" / "jarvis_recording.avi")
    )

    if action == "start":

        if _recording:
            return "Screen recording already running."

        _recording = True

        _record_thread = threading.Thread(
            target=_record_screen,
            args=(output,),
            daemon=True
        )

        _record_thread.start()

        if player:
            player.write_log("🎥 Screen recording started")

        return f"Started screen recording."

    elif action == "stop":

        if not _recording:
            return "No active screen recording."

        _recording = False

        if player:
            player.write_log("🛑 Screen recording stopped")

        return "Stopped screen recording."

    return "Invalid recording action."