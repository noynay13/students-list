import json
import os

data_file = os.path.join(os.path.dirname(__file__), 'tea.json')

def _ensure_file():
    if not os.path.exists(data_file):
        with open(data_file, 'w', encoding="utf-8") as f:  # แก้ utd-8 เป็น utf-8
            json.dump([], f, ensure_ascii=False, indent=2)

def _load():
    _ensure_file()
    with open(data_file, 'r', encoding="utf-8") as f:  # แก้ utd-8 เป็น utf-8
        return json.load(f)

def _save(students):
    with open(data_file, 'w', encoding="utf-8") as f:  # แก้ utd-8 เป็น utf-8
        json.dump(students, f, ensure_ascii=False, indent=2)


# CRUD Operations
def create_student(name, department, year, gpa):
    students = _load()
    student_id = max([s['id'] for s in students], default=0) + 1  # แก้ students_id เป็น student_id
    new_student = {
        'id': student_id,
        'name': name,
        'department': department,
        'year': year,
        'gpa': gpa
    }
    students.append(new_student)
    _save(students)
    return new_student


def read_all_students():
    return _load()  # เพิ่ม () ให้เรียกฟังก์ชัน


def read_student_by_id(student_id):
    students = _load()
    for student in students:
        if student['id'] == student_id:
            return student
    return None  # แก้ indentation


def update_student(student_id, **fields):
    students = _load()
    for student in students:
        if student['id'] == student_id:
            student.update(fields)
            _save(students)
            return student
    return None  # แก้ indentation


def delete_student(student_id):
    students = _load()  # แก้ student เป็น students
    new_list = [s for s in students if s['id'] != student_id]  # แก้ student เป็น students
    if len(new_list) == len(students):  # แก้ student เป็น students
        return False
    
    _save(new_list)
    return True


def sort_students(by="gpa", reverse=True):  # เปลี่ยนชื่อเป็น sort_students (พหูพจน์)
    valid_keys = {"gpa", "name", "year", "id"}
    if by not in valid_keys:
        by = "gpa"
    students = _load()
    return sorted(students, key=lambda x: x[by], reverse=reverse)  # เพิ่มการ sort และ return


# ฟังก์ชันค้นหาเพิ่มเติม
def search_students(search_type="name", search_value=None):
    """
    ค้นหานักเรียนตามเงื่อนไข
    search_type: 'name', 'department', 'year', 'gpa_range'
    search_value: ค่าที่ต้องการค้นหา
    """
    if search_value is None:
        return []
    
    students = _load()
    results = []
    
    if search_type == "name":
        # ค้นหาชื่อแบบ partial match (ไม่ case sensitive)
        search_value = str(search_value).lower()
        results = [s for s in students if search_value in s['name'].lower()]
    
    elif search_type == "department":
        # ค้นหาตามภาควิชา
        results = [s for s in students if s['department'].lower() == str(search_value).lower()]
    
    elif search_type == "year":
        # ค้นหาตามชั้นปี
        try:
            year = int(search_value)
            results = [s for s in students if s['year'] == year]
        except ValueError:
            return []
    
    elif search_type == "gpa_range":
        # ค้นหาตามช่วง GPA (search_value เป็น tuple (min_gpa, max_gpa))
        if isinstance(search_value, (list, tuple)) and len(search_value) == 2:
            try:
                min_gpa, max_gpa = float(search_value[0]), float(search_value[1])
                results = [s for s in students if min_gpa <= s['gpa'] <= max_gpa]
            except (ValueError, TypeError):
                return []
    
    return results


