import sys


def f(symbol):
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    for elem in COMPANIES.items():
        if symbol == elem[1]:
            if symbol in STOCKS:
                print(elem[0], STOCKS[symbol])
                return
    print("Unknown company")


if __name__ == "__main__":
    # 1 вариант через консольный ввод
    if len(sys.argv) == 2:
        f(sys.argv[1])
    else:
        # pass
        sys.exit(0)

    # 2 вариант сразу можно через ранер
    # lines = sys.stdin.readlines()
    # if lines:
    #     f(lines[0].strip().capitalize())
    # else:
    #     exit()
