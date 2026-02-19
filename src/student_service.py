# src/student_service.py
"""Service layer for managing students."""

import csv
import json
from student import Student


class StudentService:
    """Handles student operations in memory."""

    def __init__(self):
        """Initialize an empty list of students."""
        self.students = []

    def add_student(self, student_id: str, name: str) -> bool:
        """Add a student if ID is unique.

        Args:
            student_id: Unique identifier.
            name: Student's name.

        Returns:
            True if added, False if ID exists.
        """
        if self._find_by_id(student_id):
            return False
        self.students.append(Student(student_id, name))
        return True

    def remove_student(self, student_id: str) -> bool:
        """Remove a student by ID.

        Args:
            student_id: Student ID to remove.

        Returns:
            True if removed, False if not found.
        """
        student = self._find_by_id(student_id)
        if not student:
            return False
        self.students.remove(student)
        return True

    def print_list(self) -> None:
        """Print all students."""
        if not self.students:
            print("No students found.")
            return
        print("Students:")
        for s in self.students:
            print(f"- {s.student_id}: {s.name}")

      # JSON 导出方法（B 的）
    def export_students_json(self, file_path: str) -> None:
        data = [{"id": s.student_id, "name": s.name} for s in self.students]
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    # XML 导出方法（你的）
    def export_students_xml(self, file_path: str) -> None:
        from xml.etree.ElementTree import Element, SubElement, tostring
        from xml.dom import minidom

        root = Element('students')

        for s in self.students:
            student_elem = SubElement(root, 'student')
            id_elem = SubElement(student_elem, 'id')
            id_elem.text = s.student_id
            name_elem = SubElement(student_elem, 'name')
            name_elem.text = s.name

        xml_str = minidom.parseString(tostring(root)).toprettyxml(indent="  ")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(xml_str)

    def _find_by_id(self, student_id: str) -> Student | None:
        for s in self.students:
            if s.student_id == student_id:
                return s
        return None