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