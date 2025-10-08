import coneccion
def nuevo_propietario(dni,apellido,nombre, direccion, telefono,email):
    conexion = coneccion.conectar()
    cursor = conexion.cursor()
    sql = "INSERT INTO propietarios (dni, apellido, nombre, direccion, tel, email) VALUES (%s, %s, %s, %s, %s, %s)"
    valores = (dni, apellido, nombre, direccion, telefono,email)
    cursor.execute(sql, valores)
    conexion.commit()
    print(f"Propietario {nombre} {apellido} agregado con éxito.")
    cursor.close()
    coneccion.desconectar(conexion) 
def modificar_propietario(dni,apellido,nombre, direccion, telefono,email):
    conexion = coneccion.conectar()
    cursor = conexion.cursor()
    sql = "UPDATE propietarios SET apellido=%s, nombre=%s, direccion=%s, tel=%s, email=%s WHERE dni=%s"
    valores = (apellido, nombre, direccion, telefono,email,dni)
    cursor.execute(sql, valores)
    conexion.commit()
    print(f"Propietario con ID {id} modificado con éxito.")
    cursor.close()
    coneccion.desconectar(conexion)
