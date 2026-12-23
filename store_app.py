inventory = {
    "Notebook": {"price": 40.00, "qty": 12},
    "Ballpen": {"price": 13.00, "qty": 3},
    "Notebook": {"price": 10.00, "qty": 20},
    "Notebook": {"price": 35.00, "qty": 4},
}

def view_all_items():
    print("\n----- ALL Store Items -----")
    for name, info in inventory.items():
        print(f"{name} - P{info['price']:.2f} (stock: {info['qty']})")
        
def main():
    while True:
        print("\n1. View all items")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            view_all_items()
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid")