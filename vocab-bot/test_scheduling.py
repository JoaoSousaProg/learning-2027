from scheduling import next_interval



def test_correct_answer_doubles_interval():
    assert (next_interval(4,True) == 8)

def test_wrong_answer_even_interval():
    assert (next_interval(8,False) == 4)

def test_wrong_answer_odd_interval():
    assert (next_interval(5,False) == 2)

def test_wrong_answer_one_interval():
    assert (next_interval(1,False) == 1)