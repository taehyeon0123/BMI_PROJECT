
import json
import csv
import pickle
import os
from datetime import datetime


# 한 사람의 건강정보
class HealthRecord:
    def __init__(self, id, name, birth_year, gender,
                 height, weight, bmi, status):

        self.id = id
        self.name = name
        self.birth_year = birth_year
        self.gender = gender
        self.height = height
        self.weight = weight
        self.bmi = bmi
        self.status = status


# 여러 사람의 건강정보 관리
class HealthManager:
    def __init__(self):
        self.records = []

    # 식별번호 자동 생성
    def generate_id(self):
        year = datetime.now().year
        number = 1

        while True:
            new_id = f"P{year}-{number:04d}"

            if self.get_record(new_id) is None:
                return new_id

            number += 1

    # 전체 정보 조회
    def list_records(self):
        return self.records

    # 식별번호로 조회
    def get_record(self, record_id):
        for record in self.records:
            if record.id == record_id:
                return record

        return None

    # 이름 또는 식별번호 검색
    def search_records(self, keyword):
        result = []

        for record in self.records:
            if keyword.lower() in record.name.lower():
                result.append(record)

            elif keyword.lower() in record.id.lower():
                result.append(record)

        return result

    # 중복 검사
    def check_duplicate(self, record, exclude_id=None):
        for old in self.records:

            if old.id == exclude_id:
                continue

            if old.id == record.id:
                return True

            if (old.name.lower() == record.name.lower()
                    and old.birth_year == record.birth_year
                    and old.gender == record.gender):
                return True

        return False

    # 정보 추가
    def add_record(self, record):
        if self.check_duplicate(record):
            raise ValueError("이미 등록된 정보입니다.")

        self.records.append(record)

    # 정보 수정
    def update_record(self, record_id, new_record):
        old = self.get_record(record_id)

        if old is None:
            raise ValueError("등록된 정보가 없습니다.")

        if self.check_duplicate(new_record, record_id):
            raise ValueError("중복된 정보입니다.")

        old.name = new_record.name
        old.birth_year = new_record.birth_year
        old.gender = new_record.gender
        old.height = new_record.height
        old.weight = new_record.weight
        old.bmi = new_record.bmi
        old.status = new_record.status

    # 정보 삭제
    def delete_record(self, record_id):
        record = self.get_record(record_id)

        if record is None:
            raise ValueError("등록된 정보가 없습니다.")

        self.records.remove(record)

    # JSON 파일 저장
    def save_json(self, filename):
        data = []

        for record in self.records:
            data.append(vars(record))

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    # JSON 파일 불러오기
    def load_json(self, filename):
        if not os.path.exists(filename):
            return

        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.records = []

        for item in data:
            record = HealthRecord(**item)
            self.add_record(record)

    # CSV 파일 저장
    def save_csv(self, filename):
        with open(filename, "w", newline="",
                  encoding="utf-8-sig") as file:

            writer = csv.writer(file)

            writer.writerow([
                "id", "name", "birth_year", "gender",
                "height", "weight", "bmi", "status"
            ])

            for r in self.records:
                writer.writerow([
                    r.id, r.name, r.birth_year,
                    r.gender, r.height, r.weight,
                    r.bmi, r.status
                ])

    # CSV 파일 불러오기
    def load_csv(self, filename):
        if not os.path.exists(filename):
            return

        with open(filename, "r",
                  encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)
            self.records = []

            for row in reader:
                record = HealthRecord(
                    row["id"],
                    row["name"],
                    int(row["birth_year"]),
                    row["gender"],
                    float(row["height"]),
                    float(row["weight"]),
                    float(row["bmi"]),
                    row["status"]
                )

                self.add_record(record)

    # Pickle 파일 저장
    def save_pickle(self, filename):
        with open(filename, "wb") as file:
            pickle.dump(self.records, file)

    # Pickle 파일 불러오기
    def load_pickle(self, filename):
        if not os.path.exists(filename):
            return

        with open(filename, "rb") as file:
            self.records = pickle.load(file)
