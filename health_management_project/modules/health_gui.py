
import tkinter as tk
from tkinter import ttk, messagebox
import os

from .health_logic import make_record
from .health_logic import calculate_statistics


class HealthGUI:

    def __init__(self, root, manager):
        self.root = root
        self.manager = manager

        root.title("BMI 건강정보 관리 프로그램")
        root.geometry("1000x650")

        self.create_widgets()
        self.show_records()

    # 화면 구성
    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="BMI 건강정보 관리 프로그램",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # 입력창 영역
        frame = tk.Frame(self.root)
        frame.pack()

        labels = [
            "이름", "출생연도", "성별",
            "키(cm)", "몸무게(kg)"
        ]

        self.entries = []

        for i in range(len(labels)):

            tk.Label(
                frame, text=labels[i]
            ).grid(row=i, column=0, padx=10, pady=5)

            if i == 2:
                entry = ttk.Combobox(
                    frame,
                    values=["남", "여"],
                    state="readonly"
                )
                entry.set("남")

            else:
                entry = tk.Entry(frame, width=23)

            entry.grid(row=i, column=1, pady=5)
            self.entries.append(entry)

        # 버튼 영역
        buttons = tk.Frame(self.root)
        buttons.pack(pady=10)

        tk.Button(
            buttons, text="등록",
            command=self.add_record
        ).pack(side="left", padx=5)

        tk.Button(
            buttons, text="수정",
            command=self.update_record
        ).pack(side="left", padx=5)

        tk.Button(
            buttons, text="삭제",
            command=self.delete_record
        ).pack(side="left", padx=5)

        tk.Button(
            buttons, text="전체 조회",
            command=self.show_records
        ).pack(side="left", padx=5)

        # 검색 영역
        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=5)

        self.search_entry = tk.Entry(
            search_frame, width=25
        )
        self.search_entry.pack(side="left")

        tk.Button(
            search_frame, text="검색",
            command=self.search_record
        ).pack(side="left", padx=5)

        # 건강정보 표
        columns = (
            "식별번호", "이름", "출생연도",
            "성별", "키", "몸무게", "BMI", "판정"
        )

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=8
        )

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(
                column, width=110, anchor="center"
            )

        self.tree.pack(pady=10)

        # 표 클릭 시 입력창에 정보 표시
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_record
        )

        # 통계 표시
        self.statistics_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12)
        )
        self.statistics_label.pack(pady=5)

        # 파일 저장 및 불러오기 버튼
        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=10)

        tk.Button(
            file_frame,
            text="JSON 저장",
            command=lambda: self.save_file("json")
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            file_frame,
            text="CSV 저장",
            command=lambda: self.save_file("csv")
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            file_frame,
            text="Pickle 저장",
            command=lambda: self.save_file("pkl")
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            file_frame,
            text="JSON 불러오기",
            command=lambda: self.load_file("json")
        ).grid(row=1, column=0, padx=5)

        tk.Button(
            file_frame,
            text="CSV 불러오기",
            command=lambda: self.load_file("csv")
        ).grid(row=1, column=1, padx=5)

        tk.Button(
            file_frame,
            text="Pickle 불러오기",
            command=lambda: self.load_file("pkl")
        ).grid(row=1, column=2, padx=5)

    # 입력창의 정보 가져오기
    def get_input(self, record_id):

        name = self.entries[0].get()
        birth_year = int(self.entries[1].get())
        gender = self.entries[2].get()
        height = float(self.entries[3].get())
        weight = float(self.entries[4].get())

        return make_record(
            record_id, name, birth_year,
            gender, height, weight
        )

    # 건강정보 등록
    def add_record(self):
        try:
            record_id = self.manager.generate_id()
            record = self.get_input(record_id)

            self.manager.add_record(record)
            self.show_records()

            messagebox.showinfo("완료", "등록되었습니다.")

        except ValueError as error:
            messagebox.showerror("오류", str(error))

    # 건강정보 수정
    def update_record(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "알림", "수정할 사람을 선택하세요."
            )
            return

        try:
            values = self.tree.item(selected[0])["values"]
            record_id = values[0]

            record = self.get_input(record_id)

            self.manager.update_record(
                record_id, record
            )

            self.show_records()
            messagebox.showinfo("완료", "수정되었습니다.")

        except ValueError as error:
            messagebox.showerror("오류", str(error))

    # 건강정보 삭제
    def delete_record(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "알림", "삭제할 사람을 선택하세요."
            )
            return

        values = self.tree.item(selected[0])["values"]
        record_id = values[0]

        answer = messagebox.askyesno(
            "삭제", "정말 삭제하시겠습니까?"
        )

        if answer:
            self.manager.delete_record(record_id)
            self.show_records()

    # 건강정보 검색
    def search_record(self):
        keyword = self.search_entry.get()

        records = self.manager.search_records(keyword)

        self.show_records(records)

    # 표에 건강정보 출력
    def show_records(self, records=None):

        for item in self.tree.get_children():
            self.tree.delete(item)

        if records is None:
            records = self.manager.list_records()

        for r in records:
            self.tree.insert(
                "", "end",
                values=(
                    r.id, r.name, r.birth_year,
                    r.gender, r.height, r.weight,
                    r.bmi, r.status
                )
            )

        average, deviation = calculate_statistics(records)

        self.statistics_label.config(
            text=f"인원: {len(records)}명   "
                 f"평균 BMI: {average}   "
                 f"표준편차: {deviation}"
        )

    # 선택한 사람의 정보를 입력창에 표시
    def select_record(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0])["values"]

        for i in range(5):

            if i == 2:
                self.entries[i].set(values[i + 1])

            else:
                self.entries[i].delete(0, tk.END)
                self.entries[i].insert(0, values[i + 1])

    # 저장할 파일 경로 생성
    def get_filename(self, extension):

        project_path = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        data_path = os.path.join(project_path, "data")

        os.makedirs(data_path, exist_ok=True)

        return os.path.join(
            data_path,
            "health_data." + extension
        )

    # 파일 저장
    def save_file(self, extension):
        filename = self.get_filename(extension)

        try:
            if extension == "json":
                self.manager.save_json(filename)

            elif extension == "csv":
                self.manager.save_csv(filename)

            else:
                self.manager.save_pickle(filename)

            messagebox.showinfo(
                "완료", "파일을 저장했습니다."
            )

        except Exception as error:
            messagebox.showerror("오류", str(error))

    # 파일 불러오기
    def load_file(self, extension):
        filename = self.get_filename(extension)

        if not os.path.exists(filename):
            messagebox.showwarning(
                "알림", "저장된 파일이 없습니다."
            )
            return

        try:
            if extension == "json":
                self.manager.load_json(filename)

            elif extension == "csv":
                self.manager.load_csv(filename)

            else:
                self.manager.load_pickle(filename)

            self.show_records()

            messagebox.showinfo(
                "완료", "파일을 불러왔습니다."
            )

        except Exception as error:
            messagebox.showerror("오류", str(error))
