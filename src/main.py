import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from data_manager.record_manager import RecordManager
from ui.menu import Menu


def main():
    manager = RecordManager()
    menu = Menu(manager)
    menu.run()


if __name__ == "__main__":
    main()