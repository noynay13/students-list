from student import (
    create_student,
    read_all_students,
    read_student_by_id,
    update_student,
    delete_student,
    search_students,
    sort_students
)


def menu_loop():
    """แสดงเมนูหลักและจัดการการเลือก"""
    while True:
        print("\n╔════════════════════════════════════════╗")
        print("║           เมนูหลัก                       ║")
        print("╠════════════════════════════════════════╣")
        print("║  1. Create                             ║")
        print("║  2. Read All                           ║")
        print("║  3. Read by ID                         ║")
        print("║  4. Update by ID                       ║")
        print("║  5. Delete by ID                       ║")
        print("║  6. Exit                               ║")
        print("║  7. Search                             ║")
        print("║  8. Sort                               ║")
        print("╚════════════════════════════════════════╝")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        # 1. Create
        if choice == "1":
            print("\n--- Create New Student ---")
            name = input("Enter name: ").strip()
            department = input("Enter department: ").strip()
            year = int(input("Enter year (1-4): "))
            gpa = float(input("Enter GPA (0.00-4.00): "))
            student = create_student(name, department, year, gpa)
            print("เรียบร้อย")
        
        # 2. Read All
        elif choice == "2":
            print("\n--- All Students ---")
            for student in read_all_students():
                for key, value in student.items():
                    print(f"{key}:{value}")
            
            
        # 3. Read by ID
        elif choice == "3":
            print("\n--- Read Student by ID ---")
            student_id = int(input("Enter student ID: "))
            print(read_student_by_id(student_id))
            
             
        
        # 4. Update by ID
        elif choice == "4":
            print("\n--- Update Student by ID ---")
            student_id = int(input("Enter student ID to update: "))
            student = read_student_by_id(student_id)
            print("\nEnter new data (press Enter to keep current value):")
                
            updates = {}
                
            name = input(f"Name [{student['name']}]: ").strip()
            if name:
                updates['name'] = name
                
            dept = input(f"Department [{student['department']}]: ").strip()
            if dept:
                 updates['department'] = dept
                
            year_str = input(f"Year [{student['year']}]: ").strip()
            if year_str:
                     year = int(year_str)
                     if 1 <= year <= 4:
                      updates['year'] = year
                     else:
                        print("Warning: Year must be 1-4, keeping current value")
                
            gpa_str = input(f"GPA [{student['gpa']:.2f}]: ").strip()
            if gpa_str: 
                  gpa = float(gpa_str)
                  if 0 <= gpa <= 4:
                       updates['gpa'] = gpa
                  else:
                      print("Warning: GPA must be 0-4, keeping current value")
        
            if updates:
             updated_student = update_student(student_id, **updates)
             print("อัพเดตแล้ว")
                   
          
        
        # 5. Delete by ID
        elif choice == "5":
            print("\n--- Delete Student by ID ---")
            student_id = int(input("Enter student ID to delete: "))
            delete_student(student_id)
            print("ลบแล้ว")
            
                    
            
        
        # 6. Exit
        elif choice == "6":
            print("\nGoodbye!")
            break
        
        # 7. Search
        elif choice == "7":
            print(search_students())
            
           

        elif choice == "8":
            print(sort_students())
           


if __name__ == "__main__":
    menu_loop()