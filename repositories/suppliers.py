import pymysql
from database.connection import get_connection

def get_all_suppliers():

    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            query = """
                SELECT *
                FROM suppliers
                ORDER BY supplier_id
            """

            cursor.execute(query)

            return cursor.fetchall()

    except pymysql.MySQLError as e:
        print(f'Error retrieving suppliers: {e}')
        return None

    finally:
        connection.close()
def create_supplier(supplier_name,email,phone):

    connection = get_connection()    

    if connection is None:
        return None

    try:
        with connection.cursor() as cursor:

            query = """
                INSERT INTO suppliers
                (supplier_name,email,phone)
                VALUES (%s,%s,%s)
            """

            cursor.execute(
                query,
                (supplier_name,email,phone)
            )

            connection.commit()

            return cursor.lastrowid

    except pymysql.MySQLError as e:
        connection.rollback()
        print(f'Error creating supplier: {e}')
        return None

    finally:
        connection.close()

def get_supplier_by_id(supplier_id):

    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:

            query = """
                SELECT *
                FROM suppliers
                WHERE supplier_id = %s
            """

            cursor.execute(query,(supplier_id,))

            return cursor.fetchone()

    except pymysql.MySQLError as e:
        print(f'Error retrieving supplier: {e}')
        return None

    finally:
        connection.close()

def update_supplier(suplier_id,supplier_name,email,phone):

    connection = get_connection()

    if connection is None:
        return False

    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:

            query = """
                UPDATE suppliers
                SET supplier_name = %s,
                    email = %s,
                    phone = %s
                WHERE supplier_id = %s
            """

            cursor.execute(
                query,
                (supplier_name,email,phone,suplier_id)
            )

            connection.commit()

            return cursor.rowcount > 0

    except pymysql.MySQLError as e:
        connection.rollback()
        print(f'Error updating supllier: {e}')
        return False

    finally:
        connection.close()

def activate_supplier(supplier_id):
    connection = get_connection()

    if connection is None:
        return False

    try:
        with connection.cursor() as cursor:
            query = """
                UPDATE suppliers
                SET is_active = TRUE
                WHERE supplier_id = %s
                  AND is_active = FALSE
            """

            cursor.execute(query, (supplier_id,))
            connection.commit()

            return cursor.rowcount > 0

    except pymysql.MySQLError as e:
        connection.rollback()
        print(f"Error activating supplier: {e}")
        return False

    finally:
        connection.close()

def deactivate_supplier(supplier_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        with connection.cursor() as cursor:

            query = """
                UPDATE suppliers
                SET is_active = FALSE
                WHERE supplier_id = %s
                AND is_active = TRUE
            """

            cursor.execute(query,(supplier_id,))
            connection.commit()

            return cursor.rowcount > 0

    except pymysql.MySQLError as e:
        connection.rollback()
        print(f'Error updating supplier: {e}')
        return False

    finally:
        connection.close()
