def data_types():
    num = 9
    str_word = 'a'
    float_num = 1.3
    bool_n = True
    lst = [1, 2, 3]
    dct = {"one": 1, "two": 2}
    tuple_mas = (1, 'a', 7, 0)
    set_mas = {1, 2, 3, 4}
    print([type(num).__name__, type(str_word).__name__, type(float_num).__name__, type(bool_n).__name__,
           type(lst).__name__, type(dct).__name__, type(tuple_mas).__name__, type(set_mas).__name__])


if __name__ == '__main__':
    data_types()
