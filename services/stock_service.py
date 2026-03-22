from db.connection import execute_query

def init_stock(product_id, quantity=0, min_threshold=5):
    query = """
        INSERT INTO stock (product_id, quantity, min_threshold)
        VALUES (%s, %s, %s)
        RETURNING id
    """

    result = execute_query(
        query,
        (product_id, quantity, min_threshold),
        fetchone=True
    )

    return result


def update_stock(product_id, quantity):
    query = """
        UPDATE stock
        SET quantity = %s,
            last_updated = CURRENT_TIMESTAMP
        WHERE product_id = %s
    """

    execute_query(query, (quantity, product_id))


def get_stock(product_id):
    query = """
        SELECT *
        FROM stock
        WHERE procuct_id = %s
    """

    result = execute_query(
        query,
        (product_id,),
        fetchone=True
    )

def get_inventory():
    query = """
        SELECT
            p.name,
            p.sku,
            p.price,
            s.quantity,
            s.min_threshold,
            s.last_updated
        FROM products p
        JOIN stock s ON p.id = s.product_id
        ORDER BY p.id ASC
    """

    return execute_query(query, fetch=True)