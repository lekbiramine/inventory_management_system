from db.connection import execute_query

def get_low_stock_items():
    query = """
        SELECT
            p.name,
            p.sku,
            s.quantity,
            s.min_threshold
        FROM stock s
        JOIN products p ON s.product_id = p.id
        WHERE s.quantity <= s.min_threshold
        ORDER BY s.quantity ASC
    """

    return execute_query(query, fetch=True)

def print_low_stock_alerts():
    items = get_low_stock_items()

    if not items:
        print("✅ All stock levels are healthy.")
        return
    
    print("\n⚠️ LOW STOCK ALERTS ⚠️\n")

    for item in items:
        print(
            f"{item['name']} ({item['sku']}) => "
            f"{item['quantity']} left (min: {item['min_threshold']})"
        )

def is_low_stock(product_id):
    query = """
        SELECT quantity, min_threshold
        FROM stock
        WHERE product_id = %s
    """

    result = execute_query(
        query,
        (product_id,),
        fetchone=True
    )

    if not result:
        raise ValueError(f"Product {product_id} not found")
    
    return result["quantity"] <= result["min_threshold"]