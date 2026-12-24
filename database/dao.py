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
            result.append(int(row[0]))

        cursor.close()
        conn.close()
        return result

    def get_squadre(self):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor()
        query = """ select t.id, t.year, t.team_code , t.name, sum(s.salary ) as salario_team
                    from team t, salary s
                    where s.team_id = t.id
                    group by t.id"""

        cursor.execute(query)

        for row in cursor:
            result.append(Squadre(*row))

        cursor.close()
        conn.close()
        return result

