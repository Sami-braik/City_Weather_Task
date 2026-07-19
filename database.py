import pyodbc 
DRIVER_NAME="SQL SERVER"
SERVER_NAME=r"DESKTOP-BF0UD5H\SQLMAIN"
DATABASE_NAME="WHETHER_TASK"

CONNECTION_STRING=f"""

    DRIVER={DRIVER_NAME};SERVER={SERVER_NAME};DATABASE={DATABASE_NAME};Trust_Connection=yes;

"""
conn=pyodbc.connect(CONNECTION_STRING)
cursor=conn.cursor()



def add_city(city_name,latitude,longitude):
    cursor.execute(f"""
    INSERT INTO CITY (CITY_NAME, LATITUDE, LONGITUDE)
    VALUES(?,?,?)
    """,(city_name, latitude, longitude))
    conn.commit()


def get_latitude_and_longitude(city_name):
    cursor.execute(f"""
        SELECT LATITUDE , LONGITUDE
        FROM CITY
        WHERE CITY_NAME = ?
    """, (city_name,))

    result=cursor.fetchone()
    return result


def check_if_city_exist_in_database(city_name):
    cursor.execute(f"""
        SELECT CITY_NAME
        FROM CITY
        WHERE CITY_NAME = ?
    """, (city_name,))
    city=cursor.fetchone()
    if city is not None:
        return True
    else:
        return False






