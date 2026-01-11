import os
FILENAME = "contacts.txt"
# меню, додати контакт, видалити контакт, переглянути всі, знайти за їм'ям

#Завантаження контактів з файлу
def load_contacts():
    if not os.path.exists(FILENAME):
        return []
    else:
        contacts = []
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                if ":" not in line:
                    continue
                name, phone = line.split(":", 1)
                contacts = (name.strip(), phone.strip())
                contacts.append(contacts)
        return contacts

#add contact
def save_contacts(contacts):
    with open(FILENAME, "w", encoding="utf-8") as file:
        for name, phone in contacts:
            file.write(f"{name}: {phone}\n")


def add_contact(contacts):
    name = input("Введіть ім'я контакту: ").strip()
    if not name:
        print("Ім'я не може бути порожнім.")
        return
    phone = input("Введіть номер телефону: ").strip()
    if not phone:
        print("Номер телефону не може бути порожнім.")
        return
    contacts.append((name, phone))
    save_contacts(contacts)
    print("Контакт додано.")


# Показати всі контакти 
def show_contacts(contacts):
    if not contacts:
        print("\nСписок контактів порожній.")
        return
    
    print("\nВсі контактів:")
    for i, (name, phone) in enumerate(contacts, 1):
        print(f"{i:2}. {name:10} - {phone}")
    print()


# Видалити контакт
def delete_contacnts(contacts):
    query = input("\nім'я контакту для видалення: ").strip().lower()
    if not query:
        print("Ім'я не може бути порожнім.")
        return
    to_delete = []
    for name, phone in contacts:
        if query in name.lower():
            to_delete.append(name, phone)
    
    if not to_delete:
        print("Таких контактів не знайдено.")
        return
    
    if len(to_delete) == 1:
        name, phone = to_delete[0]
        print(f"Знайдено контакт: {name} {phone}")
        if input('Видалити? (так/ні): ').split().lower() == 'так':
            contacts.remove((name, phone))
            save_contacts(contacts)
            print("Контакт видалено.")
        else:
            print("Видалення скасовано.")
    else:
        print("\nЗнайдені контакти:")
        for i, (name, phone) in enumerate(to_delete, 1):
            print(f"{i:2}. {name:10} - {phone}")
        try:
            num = int(input("Введіть номер контакту для видалення: "))
            if num == 0:
                print("Видалення скасовано.")
                return
            if 1 <= num <= len(to_delete):
                name, phone = to_delete[num - 1]
                contacts.remove((name, phone))
                print("Контакт видалено.")
        except:
            print("Невірний ввід.")
        


def show_menu():
    print("\n" + "-" * 35)
    print("  КНОНТАКТИ  ")
    print("-" * 35)
    print("1 - Додати контакт")
    print("2 - Видалити всі")
    print("3 - Знайти контакт за ім'ям")
    print("4 - Видалити контакт")
    print("5 - Вихід")
    print("-" * 35)

def actions():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input().strip()

        if choice == "1":
            pass
        elif choice == "2":
            pass
        elif choice == "3":
            pass
        elif choice == "4":
            pass
        elif choice == "0":
            pass
        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    actions()