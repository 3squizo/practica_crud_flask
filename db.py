import mysql.connector

# Cantidad de estudiantes por página (con 15 estudiantes salen 3 páginas)
POR_PAGINA = 5


def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="academico",
    )


#CARRERAS

def listar_carreras():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            """
            SELECT c.id, c.nombre, c.descripcion,
                   COUNT(e.id) AS total_estudiantes
            FROM carreras c
            LEFT JOIN estudiantes e ON e.carrera_id = c.id
            GROUP BY c.id, c.nombre, c.descripcion
            ORDER BY c.nombre
            """
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def obtener_carrera(id):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, nombre, descripcion FROM carreras WHERE id = %s",
            (id,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conexion.close()


def existe_nombre_carrera(nombre, excluir_id=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT COUNT(*) AS n FROM carreras WHERE nombre = %s"
        params = [nombre]
        if excluir_id is not None:
            sql += " AND id <> %s"
            params.append(excluir_id)
        cursor.execute(sql, tuple(params))
        return cursor.fetchone()["n"] > 0
    finally:
        cursor.close()
        conexion.close()


def contar_estudiantes_de_carrera(id):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT COUNT(*) AS n FROM estudiantes WHERE carrera_id = %s",
            (id,),
        )
        return cursor.fetchone()["n"]
    finally:
        cursor.close()
        conexion.close()


def crear_carrera(nombre, descripcion):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)",
            (nombre, descripcion),
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def actualizar_carrera(id, nombre, descripcion):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s",
            (nombre, descripcion, id),
        )
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def eliminar_carrera(id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("DELETE FROM carreras WHERE id = %s", (id,))
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


#ESTUDIANTES

def _armar_filtros(busqueda, carrera_id):
    condiciones = []
    params = []
    if busqueda:
        patron = f"%{busqueda}%"
        condiciones.append("(e.apellido LIKE %s OR e.correo LIKE %s)")
        params.extend([patron, patron])
    if carrera_id:
        condiciones.append("e.carrera_id = %s")
        params.append(carrera_id)
    where = (" WHERE " + " AND ".join(condiciones)) if condiciones else ""
    return where, params


def listar_estudiantes(busqueda="", carrera_id=None, pagina=1):
    where, params = _armar_filtros(busqueda, carrera_id)
    offset = (pagina - 1) * POR_PAGINA

    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = (
            "SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, "
            "c.nombre AS carrera "
            "FROM estudiantes e "
            "JOIN carreras c ON c.id = e.carrera_id"
            + where
            + " ORDER BY e.apellido, e.nombre LIMIT %s OFFSET %s"
        )
        cursor.execute(sql, tuple(params + [POR_PAGINA, offset]))
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def contar_estudiantes(busqueda="", carrera_id=None):
    where, params = _armar_filtros(busqueda, carrera_id)

    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT COUNT(*) AS total FROM estudiantes e" + where,
            tuple(params),
        )
        return cursor.fetchone()["total"]
    finally:
        cursor.close()
        conexion.close()


def obtener_estudiante(id):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, nombre, apellido, correo, carrera_id "
            "FROM estudiantes WHERE id = %s",
            (id,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conexion.close()


def estudiantes_de_carrera(carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, nombre, apellido, correo FROM estudiantes "
            "WHERE carrera_id = %s ORDER BY apellido, nombre",
            (carrera_id,),
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def existe_correo(correo, excluir_id=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    try:
        sql = "SELECT COUNT(*) AS n FROM estudiantes WHERE correo = %s"
        params = [correo]
        if excluir_id is not None:
            sql += " AND id <> %s"
            params.append(excluir_id)
        cursor.execute(sql, tuple(params))
        return cursor.fetchone()["n"] > 0
    finally:
        cursor.close()
        conexion.close()


def crear_estudiante(nombre, apellido, correo, carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) "
            "VALUES (%s, %s, %s, %s)",
            (nombre, apellido, correo, carrera_id),
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def actualizar_estudiante(id, nombre, apellido, correo, carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "UPDATE estudiantes SET nombre = %s, apellido = %s, correo = %s, "
            "carrera_id = %s WHERE id = %s",
            (nombre, apellido, correo, carrera_id, id),
        )
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def eliminar_estudiante(id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute("DELETE FROM estudiantes WHERE id = %s", (id,))
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()
