import sys


def f(mail):
    with open("employees.tsv", "r") as f:
        for elem in f:
            data = elem.strip().split("\t")
            # print(data)
            if data[2] == mail:
                return f"Dear {data[0]}, welcome to our team! We are sure that it will be a pleasure to work with" \
                       f" you. That’s a precondition for the professionals that our company hires."


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print(f(sys.argv[1]))
    else:
        sys.exit(0)
