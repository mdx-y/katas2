import math

def get_century(year):

    century_number = math.ceil((year/100))

    century_output = str(century_number)

    if century_number == 11:
        century_output += "th"
    elif century_number == 12:
        century_output += "th"
    elif century_number == 13:
        century_output += "th"
    else:
        if century_output[1] == "1":
            century_output += "st"
        elif century_output[1] == "2":
            century_output += "nd"
        elif century_output[1] == "3":
            century_output += "rd"
        else:
            century_output += "th"

    
    return century_output










def test_for_century_number():

    assert get_century(1088) == "11th"

def test_for_12th_cent():

    assert get_century(1101) == "12th"

def test_for_13th_cent():

    assert get_century(1205) == "13th"

def test_for_ending_in_1():

    assert get_century(3011) == "31st"

def test_for_ending_in_2():

    assert get_century(4134) == "42nd"

def test_for_ending_in_3():

    assert get_century(6230) == "63rd"

def test_any_other():

    assert get_century(9999) == "100th"