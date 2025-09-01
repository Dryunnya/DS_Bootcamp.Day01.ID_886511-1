import sys

clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
           'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
           'elon@paypal.com', 'jessica@gmail.com']
participants = ['walter@heisenberg.com', 'vasily@mail.ru',
                'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
                'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']


def call_center():
    client_sp = list(set(clients) - set(recipients))
    return client_sp


def potential_clients():
    potential_sp = list(set(participants) - set(clients))
    return potential_sp


def loyalty_program():
    loyal_sp = list(set(clients) - set(participants))
    return loyal_sp


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise ValueError("limit of input data")

    comanda = sys.argv[1]
    if comanda == "call_center":
        print(call_center())
    elif comanda == "potential_clients":
        print(potential_clients())
    elif comanda == "loyalty_program":
        print(loyalty_program())
    else:
        raise ValueError("wrong input data")
