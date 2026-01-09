from dataclasses import dataclass


@dataclass
class Task:
    title: str
    description: str
    done: bool | None = False
