# Phonebook Program

phonebook = {
    "Ali": "03001234567",
    "Sara": "03211234567",
    "Hiba": "03121234567"
}

while True:
    print("\n1. Search Contact")
    print("2. Display All Names")
    print("3. Display All Numbers")
    print("4. Delete Any Contact")
    print("5. Update Any Contact")
    print("6. Delete Complete Phonebook")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        if name in phonebook:
            print("Number:", phonebook[name])
        else:
            print("Not found")

    elif choice == "2":
        for n in phonebook.keys():
            print(n)

    elif choice == "3":
        for num in phonebook.values():
            print(num)

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in phonebook:
            del phonebook[name]
            print("Deleted")
        else:
            print("Not found")

    elif choice == "5":
        name = input("Enter name to update: ")
        if name in phonebook:
            new = input("Enter new number: ")
            phonebook[name] = new
            print("Updated")
        else:
            print("Not found")

    elif choice == "6":
        phonebook.clear()
        print("Phonebook deleted")

    elif choice == "7":
        break

    else:
        print("Invalid choice")