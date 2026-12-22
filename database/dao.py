from database.DB_connect import DBConnect
from model.squadre import Squadre
class DAO:
    @staticmethod
    def query_esempio():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM esempio """

        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result
    def get_annate(self):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor()
        query = """ SELECT DISTINCT year FROM team"""

        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()

        return result

    def get_squadre(self):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor()
        query = """ SELECT * FROM team"""

        cursor.execute(query)

        for row in cursor:
            result.append(Squadre(row[0], row[1], row[2], row[19]))

        cursor.close()
        conn.close()

        return result


