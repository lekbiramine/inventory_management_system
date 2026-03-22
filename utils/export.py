from db.connection import execute_query
import pandas as pd

def export_low_stock_to_excel(filename="low_stock.xlsx"):
    query = """
    SELECT
        p.name,
        p.sku,
        s.quantity,
        s.min_threshold,
        s.last_updated
    FROM stock s
    JOIN products p ON s.product_id = p.id
    WHERE s.quantity <= s.min_threshold
    ORDER BY s.quantity ASC
    """

    data = execute_query(query, fetch=True)

    if not data:
        print("No low stock items to export.")
        return
    
    df = pd.DataFrame(data)

    df.to_excel(filename, index=False)

    print(f"Low stock report exported to {filename}")