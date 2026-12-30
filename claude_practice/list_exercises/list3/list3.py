def group_orders(orders):
    ...


def main():
    orders = [
    ["Ana", "lumpia", 3],
    ["Ben", "pancit", 1],
    ["Ana", "pancit", 2],
    ["Ben", "pancit", 2],
    ["Ana", "lumpia", 1],
    ]

    order_per_person = []
    total_per_person = 0
    item_per_person = []

    for order in orders:
        name = order[0].strip()
        if name not in order_per_person:
            order_per_person.append(name)
        

        



    print(order_per_person)
    print(item_per_person)

if __name__ == "__main__":
    main()