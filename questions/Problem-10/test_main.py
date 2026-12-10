from main import transpose

def test_transpose_basic_two():
    matrix = [[1, 2], [3, 4]]
    assert transpose(matrix) == [[1, 3], [2, 4]]

def test_transpose_basic_three():
    matrix = [[1, 2, 3], [4, 5, 6]]
    assert transpose(matrix) == [[1, 4], [2, 5], [3, 6]]

def test_transpose_empty():
    matrix = []
    assert transpose(matrix) == []

def test_transpose_empty_list_in_list():
    matrix = [[], []]
    assert transpose(matrix) == []
