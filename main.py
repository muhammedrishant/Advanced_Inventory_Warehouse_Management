
from repositories.products import (
    get_all_products,
    get_product_by_sku,
    create_product,
    update_product,
    delete_product
)

from repositories.suppliers import(
    get_all_suppliers,
    get_supplier_by_id,
    create_supplier,
    update_supplier,
    deactivate_supplier,
    activate_supplier
)

def display_products():

    print("\n========== PRODUCT LIST ==========")

    products = get_all_products()

    if products is None:
        print("Unable to retrieve products.")

    elif not products:
        print("No products available.")

    else:
        for product in products:
            print("-" * 40)
            print(f"Product ID : {product['product_id']}")
            print(f"Name       : {product['product_name']}")
            print(f"SKU        : {product['sku']}")
            print(f"Category   : {product['category']}")
            print(f"Price      : {product['price']}")


def add_product():

    print("\n========== ADD PRODUCT ==========")

    product_name = input("Enter product name: ").strip()

    while True:

        sku = input("Enter SKU: ").strip()

        if not sku:
            print("SKU cannot be empty!")
            continue

        existing_product = get_product_by_sku(sku)

        if existing_product is not None:
            print(f"\nSKU {sku} already exists!")
            print("Please enter another SKU.")
            continue

        break

    category = input("Enter category: ").strip()

    try:
        price = float(input("Enter price: "))

        if price <= 0:
            print("Price must be greater than zero.")
            return

    except ValueError:
        print("Invalid price. Please enter a number.")
        return

    product_id = create_product(
        product_name,
        sku,
        category,
        price
    )

    if product_id is not None:
        print(f"\nProduct created successfully! ID: {product_id}")

    else:
        print("\nProduct creation failed!")

def search_product():

    print("\n========== SEARCH PRODUCT ==========")

    sku = input("Enter product SKU: ").strip()

    product = get_product_by_sku(sku)

    if product is None:
        print("Product not found.")
        return

    print("\nProduct Details")
    print(f"Product ID : {product['product_id']}")
    print(f"Name       : {product['product_name']}")
    print(f"SKU        : {product['sku']}")
    print(f"Category   : {product['category']}")
    print(f"Price      : {product['price']}")

def update_product_details():

    print("\n========== UPDATE PRODUCT ==========")

    sku = input("Enter SKU of product: ").strip()

    product = get_product_by_sku(sku)

    if product is None:
        print("Product not found.")
        return

    print(f"\nCurrent product: {product['product_name']}")

    product_name = input("Enter new product name: ").strip()
    category = input("Enter new category: ").strip()

    try:
        price = float(input("Enter new price: "))

        if price <= 0:
            print("Price must be greater than zero.")
            return

    except ValueError:
        print("Invalid price.")
        return

    updated = update_product(
        product['product_id'],
        product_name,
        category,
        price
    )

    if updated:
        print("Product updated successfully!")
    else:
        print("Product update failed.")

def delete_product_details():

    print("\n========== DELETE PRODUCT ==========")

    sku = input("Enter SKU of product: ").strip()

    product = get_product_by_sku(sku)

    if product is None:
        print("Product not found.")
        return

    print(f"Product: {product['product_name']}")

    confirmation = input(
        "Permanently delete this product? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        deleted = delete_product(product['product_id'])

        if deleted:
            print("Product deleted successfully!")
        else:
            print("Deletion failed. The product may be referenced by other records.")

    else:
        print("Deletion cancelled.")

def product_menu():

    while True:

        print("\n================================")
        print("       PRODUCT MANAGEMENT")
        print("================================")
        print("1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            display_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product_details()

        elif choice == "5":
            delete_product_details()

        elif choice == "0":
            break

        else:
            print("Invalid choice. Try again.")

def main_menu():

    while True:

        print("\n==========================================")
        print("       INVENTORY MANAGEMENT SYSTEM")
        print("==========================================")

        print("1. Product Management")
        print("2. Supplier Management")
        print("3. Warehouse Management")
        print("4. Inventory Management")
        print("5. Purchase Order Management")
        print("6. Sales Order Management")
        print("7. Stock Movement Management")
        print("8. User Management")
        print("9. Reports")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            product_menu()

        elif choice == '2':
            supplier_menu()

        elif choice == "0":
            print("\nThank you for using Inventory Management System!")
            break

        elif choice in ["2", "3", "4", "5", "6", "7", "8", "9"]:
            print("This module is not implemented yet.")

        else:
            print("Invalid choice. Please try again.")

# ==================================================================

def display_suppliers():
    suppliers = get_all_suppliers()

    if suppliers is None:
        print('Unable to retrieve suppliers.')
        return

    # active_suppliers = [s for s in suppliers if s['is_active']]

    # if not active_suppliers:
    #     print('No active suppliers found.')
    #     return

    print("\n========== SUPPLIER LIST ==========")

    for supplier in suppliers:

        status = 'Active' if supplier['is_active'] else 'Inactive'

        print(f"""
Supplier ID   : {supplier['supplier_id']}
Supplier Name : {supplier['supplier_name']}
Email         : {supplier['email']}
Phone         : {supplier['phone']}
Status        : {status}
------------------------------------
""")

def add_supplier():
    print('\n================ADD NEW SUPPLIER=================')

    supplier_name = input('Enter supplier name: ').strip()
    email = input('Enter email: ').strip()
    phone = input('Enter phone: ').strip()

    if not supplier_name or not email or not phone:
        print('All fields are required!')
        return

    supplier_id = create_supplier(supplier_name,email,phone)

    if supplier_id is not None:
        print(f'Supplier created successfully ! ID: {supplier_id}')
    else:
        print('Failed to create supplier.')


def search_supplier():
    print("\n========== SEARCH SUPPLIER ==========")

    try:
        supplier_id = int(input("Enter supplier ID: "))
    except ValueError:
        print("Invalid supplier ID! Please enter a number.")
        return

    supplier = get_supplier_by_id(supplier_id)

    if supplier is None:
        print("Supplier not found.")
        return

    if not supplier['is_active']:
        print("This supplier is inactive.")
        return

    print("\nSupplier Details")
    print("-------------------------------")
    print(f"Supplier ID   : {supplier['supplier_id']}")
    print(f"Supplier Name : {supplier['supplier_name']}")
    print(f"Email         : {supplier['email']}")
    print(f"Phone         : {supplier['phone']}")

def update_supplier_details():
    print("\n========== UPDATE SUPPLIER ==========")

    try:
        supplier_id = int(input("Enter supplier ID: "))
    except ValueError:
        print("Invalid supplier ID!")
        return

    supplier = get_supplier_by_id(supplier_id)

    if supplier is None:
        print("Supplier not found.")
        return

    if not supplier['is_active']:
        print("Cannot update an inactive supplier.")
        return

    print("\nCurrent Supplier Details:")
    print(f"Name  : {supplier['supplier_name']}")
    print(f"Email : {supplier['email']}")
    print(f"Phone : {supplier['phone']}")

    print("\nEnter new details:")

    supplier_name = input("Enter new name: ").strip()
    email = input("Enter new email: ").strip()
    phone = input("Enter new phone: ").strip()

    if not supplier_name or not email or not phone:
        print("All fields are required!")
        return

    success = update_supplier(
        supplier_id,
        supplier_name,
        email,
        phone
    )

    if success:
        print("Supplier updated successfully!")
    else:
        print("Failed to update supplier.")

def deactivate_supplier_details():
    print("\n========== DEACTIVATE SUPPLIER ==========")

    try:
        supplier_id = int(input("Enter supplier ID: "))
    except ValueError:
        print("Invalid supplier ID!")
        return

    supplier = get_supplier_by_id(supplier_id)

    if supplier is None:
        print("Supplier not found.")
        return

    if not supplier['is_active']:
        print("Supplier is already inactive.")
        return

    print(f"\nSupplier Name: {supplier['supplier_name']}")

    confirm = input("Are you sure you want to deactivate? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Deactivation cancelled.")
        return

    success = deactivate_supplier(supplier_id)

    if success:
        print("Supplier deactivated successfully!")
    else:
        print("Failed to deactivate supplier.")

def activate_supplier_details():
    print("\n========== ACTIVATE SUPPLIER ==========")

    try:
        supplier_id = int(input("Enter supplier ID: "))
    except ValueError:
        print("Invalid supplier ID!")
        return

    supplier = get_supplier_by_id(supplier_id)

    if supplier is None:
        print("Supplier not found.")
        return

    if supplier['is_active']:
        print("Supplier is already active.")
        return

    success = activate_supplier(supplier_id)

    if success:
        print("Supplier activated successfully!")
    else:
        print("Failed to activate supplier.")

def supplier_menu():
    while True:
        print("\n========== SUPPLIER MANAGEMENT ==========")
        print("1. Display All Suppliers")
        print("2. Add Supplier")
        print("3. Search Supplier")
        print("4. Update Supplier")
        print("5. Deactivate Supplier")
        print('6. Activate Supplier')
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_suppliers()

        elif choice == "2":
            add_supplier()

        elif choice == "3":
            search_supplier()

        elif choice == "4":
            update_supplier_details()

        elif choice == "5":
            deactivate_supplier_details()

        elif choice == '6':
            activate_supplier_details()

        elif choice == "7":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main_menu()
