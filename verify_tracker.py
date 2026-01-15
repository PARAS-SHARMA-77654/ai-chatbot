
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.memory import get_memory
from core.ui import UI
from rich.console import Console
from core.styles import get_style_manager
import time

def verify_project_tracker():
    memory = get_memory()
    console = Console()
    style_manager = get_style_manager()
    ui = UI(console)
    
    print("\n--- Testing Project Creation ---")
    project = memory.create_project("NovaMind 2.0")
    print(f"Project created: {project.name}")
    
    print("\n--- Testing Task Addition ---")
    t1 = memory.add_task("Implement Brain")
    t2 = memory.add_task("Design Soul")
    t3 = memory.add_task("Conquer World")
    print(f"Tasks added: {len(project.tasks)}")
    
    print("\n--- Testing Progress Display (0%) ---")
    ui.show_project_status(project)
    
    print("\n--- Testing Task Completion ---")
    memory.complete_task(1)  # Implement Brain
    print("Completed task 1")
    
    print("\n--- Testing Progress Display (33%) ---")
    ui.show_project_status(project)
    
    print("\n--- Testing Theme Integration ---")
    style_manager.switch_theme("forest")
    print("Switched to Forest theme")
    ui.show_project_status(project)

if __name__ == "__main__":
    verify_project_tracker()
