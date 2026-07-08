class ToDoList:
    def __init__(self):
        self.__tasks = []
        self.__max_available_id = 0

    class Task:
        def __init__(self, task_id: int, description: str):
            self.__task_id = task_id
            self.__description = description
            self.__status = False

        def get_status(self) -> str:
            return "\u2713" if self.__status else "\u2717"

        def get_description(self) -> str:
            return self.__description

        def get_task_id(self) -> int:
            return self.__task_id

        def complete(self) -> None:
            self.__status = True

    def get_tasks(self) -> list:
        return self.__tasks

    def list_tasks(self) -> None:
        if not self.__tasks:
            print("Задачи отсутствуют.")
            return

        print("\nЗадачи::")
        for i, task in enumerate(self.__tasks, 1):
            print(f"{i}. {task.get_description()} {task.get_status()} (id={task.get_task_id()})")

    def __add_task(self, task: str) -> None:
        task = self.Task(self.__max_available_id, task)
        self.__max_available_id += 1
        self.__tasks.append(task)
        print("Задача успешно добавлена.")

    def try_add_task(self) -> None:
        input_task = input("\nВведите задачу: ")
        if not input_task:
            print("Название не должно быть пустым.")
            return

        self.__add_task(input_task)

    def __remove_task(self, task_id: int) -> bool:
        for i, task in enumerate(self.get_tasks()):
            if task.get_task_id() == task_id:
                self.get_tasks().pop(i)
                print(f"Задача (ID: {task_id}) успешно удалена.")
                return True
        return False

    def try_remove_task(self) -> None:
        try:
            input_id = int(input("\nВведите id задачи: "))
            if not self.__remove_task(input_id):
                print(f"Задача с ID {input_id} не найдена.")

        except ValueError:
            print("Введено некорректное значение или задача отсутствует.")

    def __complete_task(self, task_id) -> bool:
        for task in self.get_tasks():
            if task.get_task_id() == task_id:
                task.complete()
                print(f"Задача (ID: {task_id}) выполнена.")
                return True
        return False

    def try_complete_task(self) -> None:
        try:
            input_id = int(input("\nВведите id задачи: "))
            if not self.__complete_task(input_id):
                print(f"Задача с ID {input_id} не найдена.")

        except ValueError:
            print("Введено некорректное значение или задача отсутствует.")


def print_menu(menu: dict) -> None:
    print("Список задач запущен.",
          "Доступны следующие действия:",
          sep="\n")
    for key, value in menu.items():
        print(f"{key} - {value["name"]}")


def initialize_menu(to_do_list: ToDoList) -> dict:
    menu = {
        "1":
            {"name": "Вывести все задачи",
             "action": lambda: to_do_list.list_tasks()},
        "2":
            {"name": "Добавить задачу",
             "action": lambda: to_do_list.try_add_task()},
        "3":
            {"name": "Удалить задачу",
             "action": lambda: to_do_list.try_remove_task()},
        "4":
            {"name": "Завершить задачу",
             "action": lambda: to_do_list.try_complete_task()},
        "exit":
            {"name": "Выйти из программы.",
             "action": None}
    }

    return menu


def main():
    to_do_list = ToDoList()
    menu = initialize_menu(to_do_list)
    print_menu(menu)

    while True:
        input_value = input("\nВведите значение: ").strip().lower()

        if input_value in menu:
            if menu[input_value]["action"]:
                menu[input_value]["action"]()
            else:
                print("\nЗавершение работы программы.")
                break
        else:
            print("Некорректное значение. Попробуйте еще раз.")


if __name__ == "__main__":
    main()

