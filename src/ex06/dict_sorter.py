def f():
    dct = dict()
    list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
    ]
    for item, key in list_of_tuples:
        if key not in dct:
            dct[key] = []
        dct[key].append(item)
    sort_dct = dict(sorted(dct.items(), key=lambda elem: int(elem[0]), reverse=True))
    # print(sort_dct)
    for country in sort_dct.values():
        if len(country) == 1:
            print(country[0])
        else:
            for i in sorted(country):
                print(i)


if __name__ == "__main__":
    f()
