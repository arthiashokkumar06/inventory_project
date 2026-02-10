from app.database import get_connection

# GET
def get_suppliers():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT supplier_name FROM pro.suppliers")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows


# POST
def add_supplier(name: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO pro.suppliers (supplier_name) VALUES (:1)",
        [name]
    )
    conn.commit()

    cursor.close()
    conn.close()


# PUT
def update_supplier(old_name: str, new_name: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE pro.suppliers SET supplier_name=:1 WHERE supplier_name=:2",
        [new_name, old_name]
    )
    conn.commit()

    cursor.close()
    conn.close()


# DELETE
def delete_supplier(name: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM pro.suppliers WHERE supplier_name=:1",
        [name]
    )
    conn.commit()

    cursor.close()
    conn.close()
