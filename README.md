# 📋 Todo CLI

A **simple, colorful, and standalone command-line To-Do list** built with Python and [Rich](https://github.com/Textualize/rich).
Manage your tasks quickly and efficiently right from the terminal.

---

## Features

- Add, list, complete, and delete tasks ✅
- Colorful terminal output with Rich
- Persistent storage using JSON (`~/.todo_tasks.json`)
- Standalone CLI command (`todo`) after installation
- Lightweight and easy to extend

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/todo-cli.git
cd todo-cli
```

### 2. Setup using the provided script

```bash
chmod +x setup.sh
./setup.sh
```

> This will:
>
> - Upgrade build tools (`build`, `setuptools`, `wheel`)
> - Build the Python package
> - Install the `todo` CLI locally

### 3. Run the CLI

```bash
todo
```

You should see a **welcome message** with all commands.

---

## Usage

### Add a new task

```bash
todo add "Buy groceries"
```

### List all tasks

```bash
todo list
```

### Mark a task as done

```bash
todo done 1
```

### Delete a task

```bash
todo delete 2
```

### Sample Welcome Message

```
🦆 Welcome to Todo CLI!
Your simple and colorful To-Do manager.

Commands:
  todo add "Task name"     → Add a new task
  todo list                 → List all tasks
  todo done <id>            → Mark a task as done
  todo delete <id>          → Delete a task
```

---

## Project Structure

```
Todo-List-CLI/
├── todo_cli/
│   ├── __init__.py
│   └── main.py      # Main CLI logic
├── setup.py         # Package setup
├── setup.sh         # Script to build and install
├── README.md
└── .gitignore
```

---

## Dependencies

- Python 3.8+
- [Rich](https://pypi.org/project/rich/) for colorful output

Install manually if needed:

```bash
pip3 install rich
```

---

## Building a Standalone Executable

You can create a single executable so Python is **not required** on the machine:

```bash
pip3 install pyinstaller
pyinstaller --onefile -n todo todo_cli/main.py
```

The binary will appear in the `dist/` folder:

```bash
./dist/todo
```

(Optional) Move it to a global location:

```bash
sudo mv dist/todo /usr/local/bin/todo
```

Now `todo` works from **any terminal**.

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a pull request

---

## Git Setup & Build Script

We included a `setup.sh` script for convenience. It will:

- Reset uncommitted changes (optional)
- Upgrade build tools
- Build the package
- Install the CLI locally

Run it like this:

```bash
chmod +x setup.sh
./setup.sh
```

---

## License

This project is licensed under the **MIT License**.

---

## Author

**Smruti Dash**

- GitHub: [https://github.com/smrutid12](https://github.com/smrutid12)
- Portfolio: [smrutidash.com](https://smrutidash.com)
