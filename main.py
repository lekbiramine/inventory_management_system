from services.supplier_service import add_supplier, get_suppliers
from services.product_service import add_product, get_products
from services.stock_service import update_stock, get_inventory
from utils.alerts import print_low_stock_alerts
from utils.export import export_low_stock_to_excel

def menu():
    print("\n=== Inventory System ===")
    print("1. Add Supplier")
    print("2. View Suppliers")
    print("3. Add Product")
    print("4. View Products")
    print("5. View Inventory")
    print("6. Update Stock")
    print("7. Low Stock Alerts")
    print("8. Export Low Stock to Excel")
    print("9. Exit")

def main():
    while True:
        menu()
        choice = input("Choose an option: ")

        # Add supplier
        if choice == "1":
            name = input("Supplier name: ").strip().capitalize()
            email = input("Email: ").strip().lower()
            phone = input("Phone: ").strip()
            result = add_supplier(name, email, phone)
            print(f"Supplier added with ID {result['id']}")

        # View suppliers
        elif choice == "2":
            suppliers = get_suppliers()
            for s in suppliers:
                print(s)
            
        # Add Product
        elif choice == "3":
            name = input("Product name: ").strip()
            sku = input("SKU: ").upper()
            supplier_id = int(input("Supplier ID: "))
            price = float(input("Price: "))
            result = add_product(name, sku, supplier_id, price)
            print(f"Product added with ID {result['id']}")
        
        # View Products
        elif choice == "4":
            products = get_products()
            for p in products:
                print(p)
        
        # View Inventory
        elif choice == "5":
            inventory = get_inventory()
            for item in inventory:
                print(item)
        
        # Update Stock
        elif choice == "6":
            product_id = int(input("Product ID: "))
            quantity = int(input("New quantity: "))
            update_stock(product_id, quantity)
            print("Stock updated.")
        
        # Low Stock Alerts
        elif choice == "7":
            print_low_stock_alerts()
        
        # Export Low Stock to Excel
        elif choice == "8":
            export_low_stock_to_excel()
        
        # Exit
        elif choice == "9":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()