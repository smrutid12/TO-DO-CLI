from setuptools import setup, find_packages

setup(
    name="todo-cli",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "rich",
    ],
    entry_points={
        "console_scripts": [
            "todo=todo_cli.main:main",
        ],
    },
    author="Smruti Dash",
    description="A colorful terminal To-Do list CLI app",
    python_requires=">=3.8",
)
