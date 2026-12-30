def clean_menu(items):
    # RECEIVE list

    # create an empty list
    clean_list = []

    # FOR LOOP each item in the list
    for item in items:
    # REMOVE whitespace and in lower case, and split
        item = item.strip().lower().split()
    # JOIN the splitted items
        item = " ".join(item)
    # SKIP blank entries
    # DO NOT KEEP DUPLICATES, keep order of first appearance
        if item and item not in clean_list:
            clean_list.append(item)

    # RETURN a list
    return clean_list

def main():
    menu = ["  Lumpia", "pancit ", "LUMPIA", "", "   ", "Turon", "pancit", "  iced    tea  "]

    print(clean_menu(menu))


if __name__ == "__main__":
    main()