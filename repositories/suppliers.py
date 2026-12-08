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
