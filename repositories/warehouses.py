import pymysql
from database.connection import get_connection

def get_all_warehouses():
    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            query = """
                SELECT *
                FROM warehouses
                ORDER BY warehouse_id
            """

            cursor.execute(query)

            return cursor.fetchall()

    except pymysql.MySQLError as e:
        print(f'Error retrieving warehouses: {e}')
        return None

    finally:
        connection.close()