from db.connection import execute_query

def add_supplier(name, email=None, phone=None):
    query = """
        INSERT INTO suppliers (name, contact_email, phone)
        VALUES (%s, %s, %s)
        RETURNING id
    """
    result = execute_query(
        query,
        (name, email, phone),
        fetchone=True
    )

    return result

def get_suppliers():
    query = "SELECT * FROM suppliers ORDER BY id ASC"

    result = execute_query(query, fetch=True)

    return result

def get_supplier_by_id(supplier_id):
    query = """
        SELECT * FROM suppliers
        WHERE id = %s
    """

    result = execute_query(
        query,
        (supplier_id,),
        fetchone=True
    )

    return result