from billing import format_receipt


def read_items():
    items = []
    print("Add items. Leave the name empty to finish.")
    while True:
        name = input("Item name: ").strip()
        if not name:
            return items
        try:
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Price and quantity must be numbers. Item skipped.")
            continue
        if price <= 0 or quantity <= 0:
            print("Price and quantity must be above zero. Item skipped.")
            continue
        items.append((name, price, quantity))


def main():
    items = read_items()
    if items:
        print()
        print(format_receipt(items))
    else:
        print("No items entered.")


if __name__ == "__main__":
    main()
