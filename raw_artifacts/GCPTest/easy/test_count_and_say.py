from count_and_say import count_and_say, count_and_say_cleaner

# Test cases for count_and_say
def test_count_and_say_n_1():
    '''Test count_and_say with n=1, expected output is "1"'''
    assert count_and_say(1) == "1"

def test_count_and_say_n_4():
    '''Test count_and_say with n=4, expected output is "1211"'''
    assert count_and_say(4) == "1211"

def test_count_and_say_n_5():
    '''Test count_and_say with n=5, expected output is "111221"'''
    assert count_and_say(5) == "111221"

# Test cases for count_and_say_cleaner
def test_count_and_say_cleaner_n_1():
    '''Test count_and_say_cleaner with n=1, expected output is "1"'''
    assert count_and_say_cleaner(1) == "1"

def test_count_and_say_cleaner_n_4():
    '''Test count_and_say_cleaner with n=4, expected output is "1211"'''
    assert count_and_say_cleaner(4) == "1211"

def test_count_and_say_cleaner_n_5():
    '''Test count_and_say_cleaner with n=5, expected output is "111221"'''
    assert count_and_say_cleaner(5) == "111221"