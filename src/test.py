from student_service import StudentService

service = StudentService()

# 添加一些学生
service.add_student("1", "Alice")
service.add_student("2", "Bob")

# 导出 XML
service.export_students_xml("students.xml")
print("XML export done.")

# 导出 JSON
service.export_students_json("students.json")
print("JSON export done.")
