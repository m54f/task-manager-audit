import pytest
from task_manager import TaskManager

@pytest.fixture
def manager():
    return TaskManager()

def test_add_task(manager):
    task = manager.add_task("Belajar QA", "Praktikum BAB 8")
    assert task["title"] == "Belajar QA"
    assert task["done"] == False

def test_add_task_empty_title(manager):
    with pytest.raises(ValueError):
        manager.add_task("")

def test_get_task(manager):
    manager.add_task("Task 1")
    assert manager.get_task(1)["title"] == "Task 1"

def test_get_task_not_found(manager):
    assert manager.get_task(99) is None

def test_complete_task(manager):
    manager.add_task("Task 1")
    completed = manager.complete_task(1)
    assert completed["done"] == True