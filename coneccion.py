import mysql.connector
def conectar():
    try:
        conexion = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='miveterinaria'
        )
        print("Conexión exitosa")
        return conexion
    except mysql.connector.Error as err:
        print("Error al conectar:", err)
        return None
    
def desconectar(conexion):
    if conexion!=None and conexion.is_connected():
        conexion.close()
        print("Conexión cerrada")