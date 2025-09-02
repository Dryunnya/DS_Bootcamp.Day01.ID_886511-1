import sys


def f(company):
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
    if company in COMPANIES:
        if COMPANIES[company] in STOCKS:
            print(STOCKS[COMPANIES[company]])
        else:
            print("Unknown company")
    else:
        print("Unknown company")


if __name__ == "__main__":
    # 1 вариант через консольный ввод
    if len(sys.argv) == 2:
        f(sys.argv[1].lower().capitalize())
    else:
        # pass
        sys.exit(0)

    # 2 вариант сразу можно через ранер
    # lines = sys.stdin.readlines()
    # if lines:
    #     f(lines[0].strip().capitalize())
    # else:
    #     exit()
