package com.miadministracion.visitapp.database

import android.content.ContentValues
import android.content.Context
import android.util.Log
import com.miadministracion.visitapp.entities.Visita

/**
 * Repositorio que abstrae las operaciones CRUD sobre la tabla de visitas.
 *
 * Utiliza [DatabaseHelper] para acceder a la base de datos SQLite y provee
 * metodos para insertar, consultar, actualizar y eliminar registros de visitas.
 *
 * @param context Contexto de la aplicacion.
 */
class VisitaRepository(context: Context) {

    companion object {
        private const val TAG = "VisitaRepository"
    }

    private val dbHelper = DatabaseHelper(context)

    /**
     * Inserta una nueva visita en la base de datos.
     *
     * @param visita Objeto [Visita] con los datos a insertar.
     * @return ID de la fila insertada, o -1 si hubo un error.
     */
    fun insertar(visita: Visita): Long {
        return try {
            val db = dbHelper.writableDatabase
            val values = ContentValues().apply {
                put(DatabaseHelper.COLUMN_RUT, visita.rut)
                put(DatabaseHelper.COLUMN_NOMBRE, visita.nombre)
                put(DatabaseHelper.COLUMN_APELLIDO, visita.apellido)
                put(DatabaseHelper.COLUMN_FECHA_HORA_INGRESO, visita.fechaHoraIngreso)
                put(DatabaseHelper.COLUMN_DEPARTAMENTO_DESTINO, visita.departamentoDestino)
                put(DatabaseHelper.COLUMN_FECHA_HORA_SALIDA, visita.fechaHoraSalida)
            }
            val id = db.insert(DatabaseHelper.TABLE_VISITAS, null, values)
            Log.i(TAG, "Visita insertada con ID: $id")
            id
        } catch (e: Exception) {
            Log.e(TAG, "Error al insertar visita: ${e.message}", e)
            -1
        }
    }

    /**
     * Obtiene todas las visitas ordenadas por fecha de ingreso descendente.
     *
     * @return Lista de objetos [Visita].
     */
    fun obtenerTodas(): List<Visita> {
        val visitas = mutableListOf<Visita>()
        try {
            val db = dbHelper.readableDatabase
            val cursor = db.query(
                DatabaseHelper.TABLE_VISITAS,
                null,
                null,
                null,
                null,
                null,
                "${DatabaseHelper.COLUMN_FECHA_HORA_INGRESO} DESC"
            )
            cursor.use {
                while (it.moveToNext()) {
                    val visita = Visita(
                        id = it.getLong(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_ID)),
                        rut = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_RUT)),
                        nombre = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_NOMBRE)),
                        apellido = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_APELLIDO)),
                        fechaHoraIngreso = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_FECHA_HORA_INGRESO)),
                        departamentoDestino = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_DEPARTAMENTO_DESTINO)),
                        fechaHoraSalida = it.getString(it.getColumnIndexOrThrow(DatabaseHelper.COLUMN_FECHA_HORA_SALIDA))
                    )
                    visitas.add(visita)
                }
            }
            Log.d(TAG, "Se obtuvieron ${visitas.size} visitas")
        } catch (e: Exception) {
            Log.e(TAG, "Error al obtener visitas: ${e.message}", e)
        }
        return visitas
    }

    /**
     * Registra la fecha y hora de salida de una visita.
     *
     * @param id ID de la visita a actualizar.
     * @param fechaHoraSalida Fecha y hora de salida formateada como String.
     * @return Numero de filas actualizadas (1 si fue exitoso, 0 si no se encontro).
     */
    fun actualizarSalida(id: Long, fechaHoraSalida: String): Int {
        return try {
            val db = dbHelper.writableDatabase
            val values = ContentValues().apply {
                put(DatabaseHelper.COLUMN_FECHA_HORA_SALIDA, fechaHoraSalida)
            }
            val rows = db.update(
                DatabaseHelper.TABLE_VISITAS,
                values,
                "${DatabaseHelper.COLUMN_ID} = ?",
                arrayOf(id.toString())
            )
            Log.i(TAG, "Salida registrada para visita ID: $id, filas afectadas: $rows")
            rows
        } catch (e: Exception) {
            Log.e(TAG, "Error al actualizar salida: ${e.message}", e)
            0
        }
    }

    /**
     * Elimina una visita de la base de datos.
     *
     * @param id ID de la visita a eliminar.
     * @return Numero de filas eliminadas (1 si fue exitoso, 0 si no se encontro).
     */
    fun eliminar(id: Long): Int {
        return try {
            val db = dbHelper.writableDatabase
            val rows = db.delete(
                DatabaseHelper.TABLE_VISITAS,
                "${DatabaseHelper.COLUMN_ID} = ?",
                arrayOf(id.toString())
            )
            Log.i(TAG, "Visita eliminada con ID: $id, filas afectadas: $rows")
            rows
        } catch (e: Exception) {
            Log.e(TAG, "Error al eliminar visita: ${e.message}", e)
            0
        }
    }
}
