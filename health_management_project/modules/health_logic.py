
from statistics import mean, pstdev
from datetime import datetime
from .health_db import HealthRecord


# BMI 계산
def calculate_bmi(height, weight):
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    return round(bmi, 2)


# 비만도 판정
def get_status(bmi):
    if bmi < 18.5:
        return "저체중"

    elif bmi < 23:
        return "정상"

    elif bmi < 25:
        return "비만 전 단계"

    elif bmi < 30:
        return "1단계 비만"

    elif bmi < 35:
        return "2단계 비만"

    else:
        return "3단계 비만"


# 입력값 검사
def validate_input(name, birth_year, gender,
                   height, weight):

    if name.strip() == "":
        raise ValueError("이름을 입력하세요.")

    if birth_year < 1900 or birth_year > datetime.now().year:
        raise ValueError("출생연도를 확인하세요.")

    if gender not in ["남", "여"]:
        raise ValueError("성별을 선택하세요.")

    if height <= 0:
        raise ValueError("키는 0보다 커야 합니다.")

    if weight <= 0:
        raise ValueError("몸무게는 0보다 커야 합니다.")


# 건강정보 객체 생성
def make_record(record_id, name, birth_year,
                gender, height, weight):

    name = name.strip()

    validate_input(
        name, birth_year, gender, height, weight
    )

    bmi = calculate_bmi(height, weight)
    status = get_status(bmi)

    record = HealthRecord(
        record_id,
        name,
        birth_year,
        gender,
        height,
        weight,
        bmi,
        status
    )

    return record


# BMI 통계 계산
def calculate_statistics(records):
    bmi_list = []

    for record in records:
        bmi_list.append(record.bmi)

    if len(bmi_list) == 0:
        return 0, 0

    average = mean(bmi_list)
    deviation = pstdev(bmi_list)

    return round(average, 2), round(deviation, 2)
