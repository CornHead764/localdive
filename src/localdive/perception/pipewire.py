"""Read frames from the PipeWire remote granted by the desktop portal."""

from __future__ import annotations

import shutil
import subprocess
from threading import Condition, Thread

from PIL import Image


class PipeWireFrames:
    """Drain the pipeline continuously so a capture never reads queued old frames."""

    def __init__(self, fd: int, target: str, size: tuple[int, int]) -> None:
        executable = shutil.which("gst-launch-1.0")
        if executable is None:
            raise RuntimeError("Install GStreamer tools and the PipeWire GStreamer plugin")
        width, height = size
        caps = f"video/x-raw,format=RGBx,width={width},height={height},pixel-aspect-ratio=1/1"
        self._size = size
        self._condition = Condition()
        self._frame: bytes | None = None
        self._sequence = 0
        self._ended = False
        self._process = subprocess.Popen(
            [
                executable,
                "-q",
                "pipewiresrc",
                f"fd={fd}",
                target,
                "keepalive-time=150",
                "!",
                "videorate",
                "max-rate=8",
                "!",
                "videoconvert",
                "!",
                "videoscale",
                "add-borders=false",
                "!",
                caps,
                "!",
                "fdsink",
                "fd=1",
                "sync=false",
            ],
            stdout=subprocess.PIPE,
            pass_fds=(fd,),
        )
        self._reader = Thread(target=self._read, name="localdive-pipewire", daemon=True)
        self._reader.start()

    def _read(self) -> None:
        pipe = self._process.stdout
        assert pipe is not None
        length = self._size[0] * self._size[1] * 4
        try:
            while len(frame := pipe.read(length)) == length:
                with self._condition:
                    self._frame = frame
                    self._sequence += 1
                    self._condition.notify_all()
        finally:
            with self._condition:
                self._ended = True
                self._condition.notify_all()

    def capture(self) -> Image.Image:
        with self._condition:
            previous = self._sequence
            self._condition.wait_for(lambda: self._sequence > previous or self._ended, timeout=8)
            if self._ended:
                raise RuntimeError(
                    "PipeWire capture ended. Check the GStreamer PipeWire plugin and screen sharing"
                )
            if self._sequence == previous or self._frame is None:
                raise RuntimeError("No fresh PipeWire frame arrived from the selected monitor")
            frame = self._frame
        return Image.frombytes("RGB", self._size, frame, "raw", "RGBX")

    def close(self) -> None:
        if self._process.poll() is None:
            self._process.terminate()
            try:
                self._process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self._process.kill()
                self._process.wait()
        self._reader.join()
        if self._process.stdout is not None:
            self._process.stdout.close()
