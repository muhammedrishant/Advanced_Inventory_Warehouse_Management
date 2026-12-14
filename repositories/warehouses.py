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

def create_warehouse(warehouse_name, location):
    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor() as cursor:
            query = """
                INSERT INTO warehouses
                (warehouse_name,location)
                VALUES (%s,%s)
            """

            cursor.execute(query,(warehouse_name,location))
            connection.commit()

            return cursor.lastrowid

    except pymysql.MySQLError as e:
        connection.rollback()
        print(f'Error creating warehouse: {e}')
        return None

    finally:
        connection.close()

def get_warehouse_by_id(warehouse_id):
    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            query = """
                SELECT *
                FROM warehouses
                where warehouse_id = %s
            """

            cursor.execute(query,(warehouse_id,))

            return cursor.fetchone()

    except pymysql.MySQLError as e:
        print(f'Error retrieving warehouse: {e}')
        return None

    finally:
        connection.close()
        