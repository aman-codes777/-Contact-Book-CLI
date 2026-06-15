print("----- Contact Book -----")

contacts = []

while True:
    print("\n1. Add name")
    print("2. Show names")
    print("3. Remove name")
    print("4. Exit")

    user = input("Choose one option: ")

    if user == "1":
        name = input("Enter name to add: ")
        contacts.append(name)
        print(f"{name} successfully added ✅")

    elif user == "2":
        if len(contacts) == 0:
            print("Contact list is empty ❌")
        else:
            print("Your Contacts:")
            for c in contacts:
                print("-", c)

    elif user == "3":
        name = input("Enter name to remove: ")
        if name in contacts:
            contacts.remove(name)
            print(f"{name} removed successfully ❌")
        else:
            print("Name not found ❌")

    elif user == "4":
        print("Exiting Contact Book 👋")
        break

    else:
        print("Invalid choice ❗ Please select 1-4")
