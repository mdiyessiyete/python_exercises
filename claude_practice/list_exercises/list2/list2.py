def analyze_sales(sales):
    total = 0
    max_value = 0
    best_day = 0

    if not sales:
        return 0, None, []

    for day, sale in enumerate(sales, start = 1):
        total += sale
        if sale > max_value:
            max_value = sale
            best_day = day

    if total == 0:
        return 0, 1, []

    ave_sale = total / len(sales)
    slow_days = []

    for day, sale in enumerate(sales, start = 1):
        if sale < ave_sale:
            slow_days.append(day)

    return (total, best_day, slow_days)

def main():

    print(analyze_sales([450, 300, 720, 500, 720, 210]))
    print(analyze_sales([100, 100, 100]))
    print(analyze_sales([]))
    print(analyze_sales([0, 0, 0]))

if __name__ == "__main__":
    main()