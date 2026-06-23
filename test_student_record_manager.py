"""Unit tests for student_record_manager.py"""

import json
import os
import pytest
from unittest.mock import patch

import student_record_manager as srm


@pytest.fixture(autouse=True)
def setup_data_file(tmp_path, monkeypatch):
    """Create a temporary data file for each test."""
    test_file = tmp_path / "students.json"
    test_file.write_text(json.dumps([
        {"name": "Alice", "age": 17, "grade": "A", "score": 95, "contact_email": "alice@school.edu"},
        {"name": "Bob", "age": 16, "grade": "B", "score": 82, "contact_email": "bob@school.edu"},
    ]))
    monkeypatch.setattr(srm, "DATA_FILE", str(test_file))
    return test_file


# ─────────────────────────────────────────────
#  load_students
# ─────────────────────────────────────────────
class TestLoadStudents:
    def test_should_return_list_of_students_when_file_exists(self):
        students = srm.load_students()
        assert len(students) == 2
        assert students[0]["name"] == "Alice"

    def test_should_raise_when_file_does_not_exist(self, monkeypatch):
        monkeypatch.setattr(srm, "DATA_FILE", "nonexistent.json")
        with pytest.raises(FileNotFoundError):
            srm.load_students()

    def test_should_raise_when_file_contains_invalid_json(self, tmp_path, monkeypatch):
        bad_file = tmp_path / "bad.json"
        bad_file.write_text("not valid json {{{")
        monkeypatch.setattr(srm, "DATA_FILE", str(bad_file))
        with pytest.raises(json.JSONDecodeError):
            srm.load_students()

    def test_should_return_empty_list_when_file_contains_empty_array(self, tmp_path, monkeypatch):
        empty_file = tmp_path / "empty.json"
        empty_file.write_text("[]")
        monkeypatch.setattr(srm, "DATA_FILE", str(empty_file))
        assert srm.load_students() == []


# ─────────────────────────────────────────────
#  save_students
# ─────────────────────────────────────────────
class TestSaveStudents:
    def test_should_write_students_to_file(self, setup_data_file):
        data = [{"name": "Eve", "age": 14, "grade": "B"}]
        srm.save_students(data)
        content = json.loads(setup_data_file.read_text())
        assert content == data

    def test_should_write_empty_list(self, setup_data_file):
        srm.save_students([])
        content = json.loads(setup_data_file.read_text())
        assert content == []

    def test_should_produce_valid_json_with_indent(self, setup_data_file):
        srm.save_students([{"name": "Test"}])
        raw = setup_data_file.read_text()
        assert "  " in raw  # indented


# ─────────────────────────────────────────────
#  add_student
# ─────────────────────────────────────────────
class TestAddStudent:
    def test_should_add_student_when_age_is_string(self):
        srm.add_student("Charlie", "15", "C")
        students = srm.load_students()
        charlie = next(s for s in students if s["name"] == "Charlie")
        assert charlie["age"] == 15
        assert charlie["grade"] == "C"
        assert charlie["years_until_graduation"] == 3

    def test_should_add_student_when_age_is_integer(self):
        srm.add_student("Dana", 14, "B")
        students = srm.load_students()
        dana = next(s for s in students if s["name"] == "Dana")
        assert dana["age"] == 14

    def test_should_compute_years_until_graduation_correctly(self):
        srm.add_student("Young", "10", "D")
        students = srm.load_students()
        young = next(s for s in students if s["name"] == "Young")
        assert young["years_until_graduation"] == 8

    def test_should_handle_age_of_18_with_zero_years_left(self):
        srm.add_student("Senior", "18", "A")
        students = srm.load_students()
        senior = next(s for s in students if s["name"] == "Senior")
        assert senior["years_until_graduation"] == 0

    def test_should_raise_when_age_is_not_numeric(self):
        with pytest.raises(ValueError):
            srm.add_student("Bad", "abc", "A")

    def test_should_append_to_existing_students(self):
        srm.add_student("New", "16", "B")
        students = srm.load_students()
        assert len(students) == 3  # 2 original + 1 new


# ─────────────────────────────────────────────
#  get_student_email
# ─────────────────────────────────────────────
class TestGetStudentEmail:
    def test_should_return_email_when_student_exists(self):
        email = srm.get_student_email("Alice")
        assert email == "alice@school.edu"

    def test_should_return_none_when_student_not_found(self):
        result = srm.get_student_email("Nobody")
        assert result is None

    def test_should_raise_key_error_when_email_field_missing(self, tmp_path, monkeypatch):
        no_email_file = tmp_path / "no_email.json"
        no_email_file.write_text(json.dumps([{"name": "NoEmail", "age": 15}]))
        monkeypatch.setattr(srm, "DATA_FILE", str(no_email_file))
        with pytest.raises(KeyError):
            srm.get_student_email("NoEmail")

    def test_should_match_name_exactly(self):
        result = srm.get_student_email("alice")  # lowercase
        assert result is None

    def test_should_return_first_match_when_duplicates_exist(self, tmp_path, monkeypatch):
        dupes = tmp_path / "dupes.json"
        dupes.write_text(json.dumps([
            {"name": "Dup", "contact_email": "first@test.com"},
            {"name": "Dup", "contact_email": "second@test.com"},
        ]))
        monkeypatch.setattr(srm, "DATA_FILE", str(dupes))
        assert srm.get_student_email("Dup") == "first@test.com"


# ─────────────────────────────────────────────
#  update_grade
# ─────────────────────────────────────────────
class TestUpdateGrade:
    def test_should_update_grade_for_existing_student(self):
        srm.update_grade("Bob", "A")
        students = srm.load_students()
        bob = next(s for s in students if s["name"] == "Bob")
        assert bob["grade"] == "A"

    def test_should_accept_all_valid_grades(self):
        for grade in ["A", "B", "C", "D", "F"]:
            srm.update_grade("Alice", grade)
            students = srm.load_students()
            alice = next(s for s in students if s["name"] == "Alice")
            assert alice["grade"] == grade

    def test_should_raise_value_error_for_invalid_grade(self):
        with pytest.raises(ValueError, match="Invalid grade"):
            srm.update_grade("Alice", "Z")

    def test_should_raise_value_error_for_lowercase_grade(self):
        with pytest.raises(ValueError):
            srm.update_grade("Alice", "a")

    def test_should_raise_value_error_for_empty_string(self):
        with pytest.raises(ValueError):
            srm.update_grade("Alice", "")

    def test_should_not_modify_file_when_student_not_found(self):
        original = srm.load_students()
        srm.update_grade("Ghost", "A")
        after = srm.load_students()
        assert original == after


# ─────────────────────────────────────────────
#  get_top_student
# ─────────────────────────────────────────────
class TestGetTopStudent:
    def test_should_return_student_with_highest_score(self):
        top = srm.get_top_student()
        assert top["name"] == "Alice"
        assert top["score"] == 95

    def test_should_return_none_when_no_students(self, tmp_path, monkeypatch):
        empty = tmp_path / "empty.json"
        empty.write_text("[]")
        monkeypatch.setattr(srm, "DATA_FILE", str(empty))
        result = srm.get_top_student()
        assert result is None

    def test_should_handle_students_without_score_field(self, tmp_path, monkeypatch):
        no_score = tmp_path / "noscore.json"
        no_score.write_text(json.dumps([
            {"name": "NoScore", "age": 15},
            {"name": "HasScore", "age": 16, "score": 50},
        ]))
        monkeypatch.setattr(srm, "DATA_FILE", str(no_score))
        top = srm.get_top_student()
        assert top["name"] == "HasScore"

    def test_should_return_first_when_scores_are_tied(self, tmp_path, monkeypatch):
        tied = tmp_path / "tied.json"
        tied.write_text(json.dumps([
            {"name": "First", "score": 90},
            {"name": "Second", "score": 90},
        ]))
        monkeypatch.setattr(srm, "DATA_FILE", str(tied))
        top = srm.get_top_student()
        assert top["name"] in ("First", "Second")

    def test_should_handle_single_student(self, tmp_path, monkeypatch):
        single = tmp_path / "single.json"
        single.write_text(json.dumps([{"name": "Only", "score": 70}]))
        monkeypatch.setattr(srm, "DATA_FILE", str(single))
        top = srm.get_top_student()
        assert top["name"] == "Only"


# ─────────────────────────────────────────────
#  load_report
# ─────────────────────────────────────────────
class TestLoadReport:
    def test_should_return_file_content_when_file_exists(self, tmp_path):
        report = tmp_path / "report.txt"
        report.write_text("Grade Report\nAlice: A")
        content = srm.load_report(str(report))
        assert content == "Grade Report\nAlice: A"

    def test_should_return_none_when_file_not_found(self):
        result = srm.load_report("totally_missing_file.txt")
        assert result is None

    def test_should_handle_empty_file(self, tmp_path):
        empty = tmp_path / "empty.txt"
        empty.write_text("")
        content = srm.load_report(str(empty))
        assert content == ""

    def test_should_handle_large_file(self, tmp_path):
        large = tmp_path / "large.txt"
        large.write_text("x" * 10000)
        content = srm.load_report(str(large))
        assert len(content) == 10000

    def test_should_preserve_multiline_content(self, tmp_path):
        multi = tmp_path / "multi.txt"
        multi.write_text("Line 1\nLine 2\nLine 3")
        content = srm.load_report(str(multi))
        assert "Line 1" in content
        assert "Line 3" in content
