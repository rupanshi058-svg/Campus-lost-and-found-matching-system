import csv
import os

FILE = "lost_found.csv"
FIELDS = ["ID", "Type", "Name", "Category", "Location", "Color", "Date", "Contact", "Status"]


def read_items():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))


def save_items(items):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(items)


def add_item(kind):
    items = read_items()
    item = {
        "ID": str(len(items) + 1),
        "Type": kind,
        "Name": input("Item name: "),
        "Category": input("Category: "),
        "Location": input("Location: "),
        "Color": input("Color: "),
        "Date": input("Date (YYYY-MM-DD): "),
        "Contact": input("Contact: "),
        "Status": "Unmatched",
    }
    items.append(item)
    save_items(items)
    print("Item saved. ID:", item["ID"])


def match_items():
    items = read_items()
    lost = [i for i in items if i["Type"] == "Lost" and i["Status"] == "Unmatched"]
    found = [i for i in items if i["Type"] == "Found" and i["Status"] == "Unmatched"]

    for a in lost:
        for b in found:
            score = 0
            if a["Category"].lower() == b["Category"].lower():
                score += 40
            if a["Color"].lower() == b["Color"].lower():
                score += 20
            if a["Name"].lower() in b["Name"].lower() or b["Name"].lower() in a["Name"].lower():
                score += 40
            if score >= 60:
                print(f"\nPossible match: {a['Name']} / {b['Name']} ({score}%)")
                if input("Confirm match? (y/n): ").lower() == "y":
                    a["Status"] = "Matched"
                    b["Status"] = "Matched"
                    save_items(items)
                    print("Match saved.")
                    return
    print("No match found.")


def show_items():
    for item in read_items():
        print(item)


def search_items():
    word = input("Search for: ").lower()
    for item in read_items():
        if word in item["Name"].lower() or word in item["Category"].lower() or word in item["Location"].lower():
            print(item)


def main():
    while True:
        print("\n1. Report lost item\n2. Report found item\n3. Match items\n4. Show all items\n5. Search\n6. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_item("Lost")
        elif choice == "2":
            add_item("Found")
        elif choice == "3":
            match_items()
        elif choice == "4":
            show_items()
        elif choice == "5":
            search_items()
        elif choice == "6":
            break
        else:
            print("Please choose 1 to 6.")


main()
