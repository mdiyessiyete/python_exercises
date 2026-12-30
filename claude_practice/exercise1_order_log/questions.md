1. What's the difference between?

```python
item_list = {}
inventory = []
for record in clean_record:
    item = record[1].strip().lower()
    qty = record[2].strip()
    if qty.isdigit():
        qty = int(qty)
        item_record = (item, qty)
        inventory.append(item_record)
    for item, qty in inventory:
        if item not in item_list:
            item_list[item] = 0
    item_list[item] += qty
```

versus

```python
item_list = {}
    inventory = []
    for record in clean_record:
        item = record[1].strip().lower()
        qty = record[2].strip()
        if qty.isdigit():
            qty = int(qty)
            item_record = (item, qty)
            inventory.append(item_record)
        for item, qty in inventory:
            if item not in item_list:
                item_list[item] = 0
            item_list[item] += qty
```