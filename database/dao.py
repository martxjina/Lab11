from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        try:
            cursore = conn.cursor(dictionary=True)
            try:
                query = "select * from stazione"
                cursore.execute(query)
                result = []
                for row in cursore:
                    stazione = Stazione(**row)
                    result.append(stazione)
                return result
            finally:
                cursore.close()
        finally:
            conn.close()

    @staticmethod
    def read_tratte(anno):
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        try:
            cursore = conn.cursor(dictionary=True)
            try:
                query = "select * from tratta where anno <= %s"
                cursore.execute(query, (anno,))
                result = []
                for row in cursore:
                    tratta = Tratta(**row)
                    result.append(tratta)
                return result
            finally:
                cursore.close()
        finally:
            conn.close()

