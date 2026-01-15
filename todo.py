import json
import os
import argparse


# ---------- РАБОТА С ФАЙЛОМ ----------

def load_tasks():
    """
    Загружает задачи из файла tasks.json.
    Если файл не существует или повреждён — возвращает пустой список.
    """
    if not os.path.exists("tasks.json"):
        return []

    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    """
    Сохраняет список задач в файл tasks.json
    """
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


# ---------- НАСТРОЙКА CLI ----------

parser = argparse.ArgumentParser(
    description="Простой ToDo CLI менеджер"
)

parser.add_argument(
    "command",
    choices=["add", "list", "remove"],
    help="Команда: add, list, remove"
)

parser.add_argument(
    "value",
    nargs="?",
    help="Текст задачи (add) или номер задачи (remove)"
)

args = parser.parse_args()


# ---------- ОСНОВНАЯ ЛОГИКА ----------

tasks = load_tasks()

if args.command == "add":
    if not args.value:
        print("Ошибка: нужно указать текст задачи")
    else:
        tasks.append(args.value)
        save_tasks(tasks)
        print("Задача добавлена")

elif args.command == "list":
    if not tasks:
        print("Список задач пуст")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

elif args.command == "remove":
    if not args.value:
        print("Ошибка: укажи номер задачи")
    elif not args.value.isdigit():
        print("Ошибка: номер задачи должен быть числом")
    else:
        index = int(args.value) - 1
        if index < 0 or index >= len(tasks):
            print("Нет задачи с таким номером")
        else:
            removed_task = tasks.pop(index)
            save_tasks(tasks)
            print(f"Удалена задача: {removed_task}")