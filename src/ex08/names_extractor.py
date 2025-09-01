import sys

email = [
    "ivan.petrov@corp.com",
    "emma.geller@corp.com",
    "john.smith@corp.com"
]


def f(file_name):
    with open(file_name, "r") as f:
        with open("employees.tsv", "w") as file:
            file.write('Name\tSurname\tE-mail\n')
            for elem in f:
                path = elem.split('@')[0].split('.')
                name = path[0].capitalize()
                surname = path[1].capitalize()
                file.write(f"{name}\t{surname}\t{elem}")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        f(sys.argv[1])
    else:
        sys.exit(0)
