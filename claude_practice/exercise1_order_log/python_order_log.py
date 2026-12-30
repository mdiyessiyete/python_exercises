def summarize_orders(lines):
    ...

def main():
    lines = ["ana, Lumpia, 3", "carl, pancit, 5"]

    summary = {}
    clean_record = []
    for line in lines:
        entries = line.split(",")
        clean_record.append(entries)

    item_list = {}
    customer_list = {}
    inventory = []
    item_inventory = []

    items = []

    for record in clean_record:
        # individual word
        customer = record[0].strip().title()
        item = record[1].strip().lower()
        qty = record[2].strip()

        # for items
        if qty.isdigit():
            qty = int(qty)
            item_record = (item, qty)
            inventory.append(item_record)
        for item, qty in inventory:
            if item not in item_list:
                item_list[item] = 0
        item_list[item] += qty

        # for customers
        if item not in items:
            items.append(item)
        else:
            pass

        print(items)
        
        




    summary["items"] = item_list
    print(summary)
    
if __name__ == "__main__":
    main()