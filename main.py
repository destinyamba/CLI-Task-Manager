import argparse
from cli.commands import add_task, list_tasks, delete_task

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    subparsers.add_parser('add', help='Add a new task')
    subparsers.add_parser('list', help='List all tasks')
    subparsers.add_parser('delete', help='Delete a task by its ID')

    args = parser.parse_args()

    if args.command == 'add':
        add_task()
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'delete':
        delete_task()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()