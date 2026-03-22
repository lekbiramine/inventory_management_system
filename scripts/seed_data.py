from services.supplier_service import add_supplier
from services.product_service import add_product
from services.stock_service import init_stock

def seed_suppliers():
    suppliers = [
        ("Tech Corp", "tech@corp.com", "123456"),
        ("Global Supplies", "global@sup.com", "987654"),
        ("Warehouse Inc", "wh@inc.com", "555555")
    ]

    ids = []

    for name, email, phone in suppliers:
        result = add_supplier(name, email, phone)
        ids.append(result["id"])
    
    return ids

def seed_products(supplier_ids):
    products = [
        ("Laptop", "LAP123", supplier_ids[0], 1200),
        ("Mouse", "MOU456", supplier_ids[1], 25),
        ("Keyboard", "KEY789", supplier_ids[2], 45),
    ]

    ids = []

    for name, sku, supplier_id, price in products:
        result = add_product(name, sku, supplier_id, price)
        ids.append(result["id"])
    
    return ids

def seed_stock(product_ids):
    stock_data = [
        (product_ids[0], 2, 5),   # low stock
        (product_ids[1], 20, 5),  # healthy
        (product_ids[2], 1, 3),   # low stock
    ]

    for product_id, quantity, threshold in stock_data:
        init_stock(product_id, quantity, threshold)

def run_seed():
    print("Seeding database...")

    supplier_ids = seed_suppliers()
    product_ids = seed_products(supplier_ids)
    seed_stock(product_ids)

    print("Seeding completed.")

if __name__ == "__main__":
    run_seed()