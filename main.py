from files.data import (
    check,
    commands,
    create_task,
    line,
    print_task,
    starting_task,
    task_is_run,
    tasks,
    user_input,
)

status = 0
while status == 0 or status == 1:

    status = 0
    i = 0

    print(f"┌─ TaskForge v1.2 ────────────────────────────────────────────┐")
    print(f"│ ┌─ Меню ─────────┐  ┌─ Задачи ────────────────────────────┐ │")
    print(f"│ │ e. Выход       │  │ │ ID │ Name    │ Command  │ Args…   │ │")
    print(f"│ │ r. Перезапуск  │  │ │ 1  │ Name    │ echo     │ Hello…  │ │")
    print(f"│ │ 1. Добавить    │  │ │ 2  │ Ping    │ ping     │ 127.0…  │ │")
    print(f"│ │ 2. Показать    │  │ │    │         │          │         │ │")
    print(f"│ │ 3. Запустить   │  │ │    │         │          │         │ │")
    print(f"│ └────────────────┘  └─────────────────────────────────────┘ │")

    while status == 0:
        act = input("\nВыберете действие: ")
        status = check(act)
        task_is_run()

        if act in commands:
            print(f"Вы выбрали: {user_input[act]}")
            if act == commands[2]:
                task = create_task(tasks)
                if task != None:
                    tasks.append(task)
            elif act == commands[3]:
                print_task(tasks)
            elif act == commands[4]:
                starting_task(tasks)

        else:
            print(f"'{act}'\n не найдено в коммандах. Попробуйте ещё раз.")