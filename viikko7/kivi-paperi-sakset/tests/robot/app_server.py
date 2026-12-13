import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen


_process = None


def start_app_server():
    global _process
    project_root = Path(__file__).resolve().parents[2]
    with socket.socket() as port_socket:
        port_socket.bind(("127.0.0.1", 0))
        port = port_socket.getsockname()[1]

    environment = os.environ.copy()
    environment["PORT"] = str(port)
    _process = subprocess.Popen(
        [sys.executable, str(project_root / "src" / "web.py")],
        cwd=project_root,
        env=environment,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.STDOUT,
    )

    base_url = f"http://127.0.0.1:{port}"
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        if _process.poll() is not None:
            raise RuntimeError(
                f"Web app exited during startup with code {_process.returncode}"
            )
        try:
            with urlopen(base_url, timeout=1) as response:
                if response.status == 200:
                    return base_url
        except (OSError, URLError):
            time.sleep(0.1)

    stop_app_server()
    raise RuntimeError(f"Web app did not start at {base_url} within 15 seconds")


def stop_app_server():
    if _process is None or _process.poll() is not None:
        return

    _process.terminate()
    try:
        _process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        _process.kill()
        _process.wait()
