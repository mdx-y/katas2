def grade_report(grade):
    if grade > 90:
        return "A"
    if 89 > grade >= 80:
        return "B"
    if 79 > grade >= 70:
        return "C"
    if 69 > grade >= 60:
        return "D"
    if grade < 60:
        return "F"


def test_grade_report():
    assert grade_report (87) == "B"  


def test_grade_report_2():
    assert grade_report (56) == "F"

def test_grade_report_3():
    assert grade_report (115) == "A"

def teste_grade_report_4():
    assert grade_report (74) == "C"

def teste_grade_report_5():
    assert grade_report (65) == "D"



