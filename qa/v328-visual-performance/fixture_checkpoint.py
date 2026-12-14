"""Durable QA-only progress receipts; cgroup readings describe the host, not device RAM."""
import json
import os
import threading
import time
from pathlib import Path


def host_memory():
    root = Path('/sys/fs/cgroup')
    result = {}
    try:
        result['cgroup_memory_current_bytes'] = int((root / 'memory.current').read_text())
    except (OSError, ValueError):
        pass
    try:
        result['cgroup_memory_events'] = {
            key: int(value) for key, value in
            (line.split() for line in (root / 'memory.events').read_text().splitlines())
        }
    except (OSError, ValueError):
        pass
    return result


class CheckpointLog:
    def __init__(self, path):
        self.path = Path(path)
        self.lock = threading.Lock()
        with self.path.open('x', encoding='utf-8'):
            pass

    def record(self, event):
        if not isinstance(event, dict) or not isinstance(event.get('phase'), str):
            raise ValueError('invalid checkpoint event')
        row = {'event': event, 'host_monotonic_ns': time.monotonic_ns(),
               'host_memory': host_memory()}
        line = json.dumps(row, ensure_ascii=False, allow_nan=False) + '\n'
        with self.lock, self.path.open('a', encoding='utf-8') as stream:
            stream.write(line)
            stream.flush()
            os.fsync(stream.fileno())
