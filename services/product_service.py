from db.connection import execute_query

def add_product(name, sku, supplier_id, price):
    query = """
        INSERT INTO products (name, sku, supplier_id, price)
        VALUES (%s, %s, %s, %s)
        RETURNING id
"""

    result = execute_query(
        query,
        (name, sku, supplier_id, price),
        fetchone=True
    )

    return result

def get_products():
    query = """
        SELECT * FROM products
        ORDER BY id ASC
    """

    result = execute_query(query, fetch=True)

    return result

def get_product_by_id(product_id):
    query = """
        SELECT * FROM products
        WHERE id = %s
    """

    result = execute_query(
        query,
        (product_id,),
        fetchone=True
    )

    return result

def get_products_with_supplier():
    query = """
        SELECT
            p.id,
            p.name,
            p.sku,
            p.price,
            s.name AS supplier_name,
            s.contact_email
        FROM products p
        LEFT JOIN suppliers s ON p.supplier_id = s.id
        ORDER BY p.id ASC
    """

    return execute_query(query, fetch=True)