import subprocess
from dataclasses import dataclass, field

READY = "Готово к запуску"

@dataclass
class Task:
    id: int
    name: str
    command: str
    args: list[str] = field(default_factory=list)
    status: str = READY
    running: bool = False


def run_task(task: Task) -> None:
    """Выполняет задачу. Вызывается из воркера Textual (в потоке)."""
    task.running = True
    task.status = "Выполняется..."
    try:
        result = subprocess.run(
            [task.command, *task.args],
            capture_output=True,
            text=True,
            shell=True,
            timeout=60,
        )
        if result.returncode == 0:
            out = (result.stdout or result.stderr or "").strip()
            task.status = out if out else "OK (нет вывода)"
        else:
            task.status = f"Ошибка (код {result.returncode}): {(result.stderr or '').strip()}"
    except subprocess.TimeoutExpired:
        task.status = "Ошибка: таймаут (60 c)"
    except FileNotFoundError:
        task.status = f"Ошибка: команда '{task.command}' не найдена"
    except Exception as e:
        task.status = f"Ошибка: {e}"
    finally:
        task.running = False
