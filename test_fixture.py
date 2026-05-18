import pytest

@pytest.fixture
def student_name():
    return "sowmya"

def test_addiction(student_name):
    print("Student:", student_name)
    result = 2 + 3
    assert result == 5

def test_subtraction(student_name):
    print("Student:", student_name)
    result = 10 - 4
    assert result == 6
