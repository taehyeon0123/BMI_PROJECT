
import tkinter as tk

from modules.health_db import HealthManager
from modules.health_gui import HealthGUI


def main():

    # 건강정보 관리 객체 생성
    manager = HealthManager()

    # 프로그램 창 생성
    root = tk.Tk()

    # GUI 화면 생성
    app = HealthGUI(root, manager)

    # 프로그램 실행
    root.mainloop()


if __name__ == "__main__":
    main()
