# items=['sql','123','python']
# f=filter(lambda x: x.isalpha(),items)
# print(list(f))


# products = [ {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
#  {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':False}]
# expensive_stock = filter(lambda x: x['instock']==True, products)
# print(list(expensive_stock))


# course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'CorporateFinance', 'genre': 'commerce'}, 
#            {'title': 'Modern World History', 'genre': 'history'} ]
# history_cources=filter(lambda x:x['genre']=='history',course)
# print(list(history_cources))

# emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net', 'shyam.kumar@workcorp.com']
# blacklist = ('@hooya.com', '@malware.net')
# spam_emails=list(filter(lambda x: x.endswith(blacklist),emails))
# print(list(spam_emails))

# price=[100,50,200,75]
# discounted_prices=list(map(lambda x:x*0.8,price))
# print(discounted_prices)


# def skip_two(lst):
#     return lst[1:12:3]
# data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]
# print(skip_two(data))


# def remove_at_idx(lst, idx):
#     return lst[:idx] + lst[idx + 1:]
# nums = [1, 2, 3, 4, 5]
# print(remove_at_idx(nums, 2))  
# print(nums)                
    

# user_input = input("Enter a string: ")
# cleaned = ""
# for ch in user_input:
#     if ch.isalnum():
#         cleaned += ch
#     else:
#         cleaned += "#"
# print("Cleaned string:", cleaned)


# Global dictionary to store user information
# users_db = {}

# def register_user(username, password, email):
#     """
#     Registers a user by storing username, password, and email in users_db.
#     """
#     if username in users_db:
#         return "Username already exists"
    
#     users_db[username] = {
#         "password": password,
#         "email": email
#     }
#     return f"Registration successful for {username}"


# def login_user(username, password):
#     """
#     Logs in a user by verifying username and password.
#     """
#     if username not in users_db:
#         return "User not found"
    
#     if users_db[username]["password"] != password:
#         return "Incorrect password"
    
#     return f"Welcome back, {username}"


# # -------------------- Testing the Program --------------------

# # Registering three users
# print(register_user("ram", "ram123", "ram@email.com"))
# print(register_user("shyam", "shyam456", "shyam@email.com"))
# print(register_user("hari", "hari2", "hari@email.com"))  # Password assumed as 'hari2'

# # Trying to register a user with an existing username
# print(register_user("ram", "newpass", "new@email.com"))

# print("\n--- Login Tests ---")

# # Login tests
# print(login_user("ram", "ram123"))       # Correct login
# print(login_user("shyam", "wrongpass"))  # Incorrect password
# print(login_user("gita", "gita123"))     # User not found


# Product Inventory Management System using List of Dictionaries

# def is_positive_number(value, is_int=False):
#     """Validate that the input is a positive number."""
#     try:
#         num = int(value) if is_int else float(value)
#         if num > 0:
#             return num
#         else:
#             print("Error: Value must be a positive number.")
#             return None
#     except ValueError:
#         print("Error: Invalid input. Please enter a valid number.")
#         return None


# def find_product_index(inventory, product_name):
#     """Return the index of the product in inventory by name (case-insensitive)."""
#     for i, product in enumerate(inventory):
#         if product["name"].lower() == product_name.lower():
#             return i
#     return None


# def add_product(inventory):
#     print("\n--- Add New Product ---")
#     name = input("Enter product name: ").strip()

#     if not name:
#         print("Error: Product name cannot be empty.")
#         return

#     # Prevent duplicate names
#     if find_product_index(inventory, name) is not None:
#         print(f"Error: Product '{name}' already exists. Duplicate names are not allowed.")
#         return

#     # Input price
#     while True:
#         price_input = input("Enter product price: ").strip()
#         price = is_positive_number(price_input, is_int=False)
#         if price is not None:
#             break

#     # Input quantity
#     while True:
#         qty_input = input("Enter product quantity: ").strip()
#         quantity = is_positive_number(qty_input, is_int=True)
#         if quantity is not None:
#             break

#     inventory.append({"name": name, "price": price, "quantity": quantity})
#     print(f"Success: Product '{name}' added successfully.")


# def view_products(inventory):
#     print("\n--- Inventory Products ---")
#     if not inventory:
#         print("Inventory is empty.")
#         return

#     print("-" * 60)
#     print(f"{'Name':<20}{'Price':>15}{'Quantity':>12}{'Value':>13}")
#     print("-" * 60)

#     for product in inventory:
#         value = product["price"] * product["quantity"]
#         print(f"{product['name']:<20}{product['price']:>15.2f}{product['quantity']:>12}{value:>13.2f}")

#     print("-" * 60)
#     print("Displayed all products successfully.")


# def update_product(inventory):
#     print("\n--- Update Product Details ---")
#     if not inventory:
#         print("Inventory is empty. Nothing to update.")
#         return

#     name = input("Enter product name to update: ").strip()
#     index = find_product_index(inventory, name)

#     if index is None:
#         print(f"Error: Product '{name}' not found.")
#         return

#     print("Leave input blank to keep the current value.")

#     # Update price
#     while True:
#         price_input = input(f"Enter new price (current: {inventory[index]['price']}): ").strip()
#         if price_input == "":
#             break
#         price = is_positive_number(price_input, is_int=False)
#         if price is not None:
#             inventory[index]["price"] = price
#             break

#     # Update quantity
#     while True:
#         qty_input = input(f"Enter new quantity (current: {inventory[index]['quantity']}): ").strip()
#         if qty_input == "":
#             break
#         quantity = is_positive_number(qty_input, is_int=True)
#         if quantity is not None:
#             inventory[index]["quantity"] = quantity
#             break

#     print(f"Success: Product '{inventory[index]['name']}' updated successfully.")


# def delete_product(inventory):
#     print("\n--- Delete Product ---")
#     if not inventory:
#         print("Inventory is empty. Nothing to delete.")
#         return

#     name = input("Enter product name to delete: ").strip()
#     index = find_product_index(inventory, name)

#     if index is None:
#         print(f"Error: Product '{name}' not found.")
#         return

#     deleted_product = inventory.pop(index)
#     print(f"Success: Product '{deleted_product['name']}' deleted successfully.")


# def total_inventory_value(inventory):
#     print("\n--- Total Inventory Value ---")
#     if not inventory:
#         print("Inventory is empty. Total value is 0.")
#         return

#     total = sum(item["price"] * item["quantity"] for item in inventory)
#     print(f"Success: Total inventory value = {total:.2f}")


# def main():
#     # 1. Initialize inventory
#     inventory = [{'name': 'Laptop', 'price': 50000, 'quantity': 5}]

#     while True:
#         print("\n========== Inventory Management Menu ==========")
#         print("1. Add New Product")
#         print("2. View All Products")
#         print("3. Update Product Details")
#         print("4. Delete a Product")
#         print("5. Calculate Total Inventory Value")
#         print("6. Exit")
#         print("==============================================")

#         choice = input("Enter your choice (1-6): ").strip()

#         if choice == "1":
#             add_product(inventory)
#         elif choice == "2":
#             view_products(inventory)
#         elif choice == "3":
#             update_product(inventory)
#         elif choice == "4":
#             delete_product(inventory)
#         elif choice == "5":
#             total_inventory_value(inventory)
#         elif choice == "6":
#             print("Exiting program... Thank you!")
#             break
#         else:
#             print("Error: Invalid choice. Please select between 1 and 6.")


# if __name__ == "__main__":
#     main()

# Contact Management System using List of Dictionaries (Nested Data Structure)

# def is_valid_phone(phone):
#     """Validate phone number: must be exactly 10 digits."""
#     return phone.isdigit() and len(phone) == 10


# def is_valid_email(email):
#     """Validate email: must contain '@' and '.'."""
#     return ("@" in email) and ("." in email)


# def find_contact_index(contacts, name):
#     """Find contact index by name (case-insensitive)."""
#     for i, contact in enumerate(contacts):
#         if contact["name"].lower() == name.lower():
#             return i
#     return None


# def add_contact(contacts):
#     print("\n--- Add New Contact ---")
#     name = input("Enter name: ").strip()

#     if not name:
#         print("Error: Name cannot be empty.")
#         return

#     # Prevent duplicate contacts
#     if find_contact_index(contacts, name) is not None:
#         print(f"Error: Contact '{name}' already exists. Duplicate contacts are not allowed.")
#         return

#     # Validate phone
#     while True:
#         phone = input("Enter phone (10 digits): ").strip()
#         if is_valid_phone(phone):
#             break
#         print("Error: Phone number must be exactly 10 digits.")

#     # Validate email
#     while True:
#         email = input("Enter email: ").strip()
#         if is_valid_email(email):
#             break
#         print("Error: Invalid email format. Must contain '@' and '.'")

#     contacts.append({"name": name, "phone": phone, "email": email})
#     print(f"Success: Contact '{name}' added successfully.")


# def display_contacts(contacts):
#     print("\n--- All Contacts ---")
#     if not contacts:
#         print("No contacts available.")
#         return

#     print("-" * 70)
#     print(f"{'Name':<20}{'Phone':<15}{'Email':<30}")
#     print("-" * 70)

#     for contact in contacts:
#         print(f"{contact['name']:<20}{contact['phone']:<15}{contact['email']:<30}")

#     print("-" * 70)
#     print("Displayed all contacts successfully.")


# def search_contact(contacts):
#     print("\n--- Search Contact ---")
#     name = input("Enter name to search: ").strip()

#     index = find_contact_index(contacts, name)
#     if index is None:
#         print(f"Error: Contact '{name}' not found.")
#         return

#     contact = contacts[index]
#     print("\nContact Found:")
#     print(f"Name : {contact['name']}")
#     print(f"Phone: {contact['phone']}")
#     print(f"Email: {contact['email']}")


# def update_contact(contacts):
#     print("\n--- Update Contact ---")
#     if not contacts:
#         print("No contacts available to update.")
#         return

#     name = input("Enter contact name to update: ").strip()
#     index = find_contact_index(contacts, name)

#     if index is None:
#         print(f"Error: Contact '{name}' not found.")
#         return

#     print("Leave input blank to keep existing value.")

#     # Update phone
#     while True:
#         new_phone = input(f"Enter new phone (current: {contacts[index]['phone']}): ").strip()
#         if new_phone == "":
#             break
#         if is_valid_phone(new_phone):
#             contacts[index]["phone"] = new_phone
#             break
#         print("Error: Phone number must be exactly 10 digits.")

#     # Update email
#     while True:
#         new_email = input(f"Enter new email (current: {contacts[index]['email']}): ").strip()
#         if new_email == "":
#             break
#         if is_valid_email(new_email):
#             contacts[index]["email"] = new_email
#             break
#         print("Error: Invalid email format. Must contain '@' and '.'")

#     print(f"Success: Contact '{contacts[index]['name']}' updated successfully.")


# def delete_contact(contacts):
#     print("\n--- Delete Contact ---")
#     if not contacts:
#         print("No contacts available to delete.")
#         return

#     name = input("Enter contact name to delete: ").strip()
#     index = find_contact_index(contacts, name)

#     if index is None:
#         print(f"Error: Contact '{name}' not found.")
#         return

#     deleted = contacts.pop(index)
#     print(f"Success: Contact '{deleted['name']}' deleted successfully.")


# def sort_contacts(contacts):
#     print("\n--- Sort Contacts Alphabetically ---")
#     if not contacts:
#         print("No contacts available to sort.")
#         return

#     contacts.sort(key=lambda c: c["name"].lower())
#     print("Success: Contacts sorted alphabetically.")


# def main():
#     # 1. Initialize contacts
#     contacts = [{'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}]

#     while True:
#         print("\n========== Contact Management Menu ==========")
#         print("1. Add Contact")
#         print("2. Display All Contacts")
#         print("3. Search Contact by Name")
#         print("4. Update Contact Information")
#         print("5. Delete Contact")
#         print("6. Sort Contacts Alphabetically")
#         print("7. Exit")
#         print("============================================")

#         choice = input("Enter your choice (1-7): ").strip()

#         if choice == "1":
#             add_contact(contacts)
#         elif choice == "2":
#             display_contacts(contacts)
#         elif choice == "3":
#             search_contact(contacts)
#         elif choice == "4":
#             update_contact(contacts)
#         elif choice == "5":
#             delete_contact(contacts)
#         elif choice == "6":
#             sort_contacts(contacts)
#         elif choice == "7":
#             print("Exiting program... Thank you!")
#             break
#         else:
#             print("Error: Invalid choice. Please enter a number from 1 to 7.")


# if __name__ == "__main__":
#     main()
