from todo_manager import TodoManager


def show_menu():
    print("\n====== 待办事项管理器 ======")
    print("1. 查看任务")
    print("2. 添加任务")
    print("3. 完成任务")
    print("4. 删除任务")
    print("0. 退出")
    print("==========================")


def main():
    manager = TodoManager()

    while True:
        show_menu()
        choice = input("请输入你的选择：")

        if choice == "1":
            manager.show_tasks()

        elif choice == "2":
            title = input("请输入任务内容：")
            manager.add_task(title)
            print("任务已添加。")

        elif choice == "3":
            manager.show_tasks()
            index = int(input("请输入要完成的任务编号："))
            manager.mark_task_done(index)

        elif choice == "4":
            manager.show_tasks()
            index = int(input("请输入要删除的任务编号："))
            manager.delete_task(index)

        elif choice == "0":
            print("程序已退出。")
            break

        else:
            print("无效输入，请重新选择。")


if __name__ == "__main__":
    main()