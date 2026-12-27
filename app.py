"""Task Manager - simple Python backend demo (Flask-style logic without server)."""
from dataclasses import dataclass, field
from typing import List

@dataclass
class Task:
    id: int; title: str; priority: str = "Medium"; done: bool = False

class TaskManager:
    def __init__(self): self.tasks: List[Task] = []; self._id = 0
    def add(self, title, priority="Medium"):
        self._id += 1; t = Task(self._id, title, priority); self.tasks.append(t); return t
    def complete(self, task_id):
        for t in self.tasks:
            if t.id == task_id: t.done = True
    def list(self, pending_only=False):
        return [t for t in self.tasks if not pending_only or not t.done]

if __name__ == "__main__":
    tm = TaskManager(); tm.add("Apply to remote Java jobs", "High"); tm.add("Update GitHub profile")
    tm.complete(2); print(tm.list())
