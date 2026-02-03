package com.miadministracion.visitapp.database

import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import android.util.Log

/**
 * Helper para la creacion y gestion de la base de datos SQLite de visitas.
 *
 * Administra la tabla "visitas" con las columnas necesarias para registrar
 * los datos de cada visitante segun los requerimientos del sistema.
 *
 * @param context Contexto de la aplicacion.
 */
class DatabaseHelper(context: Context) :
    SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        private const val TAG = "DatabaseHelper"

        const val DATABASE_NAME = "visitas.db"
        const val DATABASE_VERSION = 1

        const val TABLE_VISITAS = "visitas"
        const val COLUMN_ID = "_id"
        const val COLUMN_RUT = "rut"
        const val COLUMN_NOMBRE = "nombre"
        const val COLUMN_APELLIDO = "apellido"
        const val COLUMN_FECHA_HORA_INGRESO = "fecha_hora_ingreso"
        const val COLUMN_DEPARTAMENTO_DESTINO = "departamento_destino"
        const val COLUMN_FECHA_HORA_SALIDA = "fecha_hora_salida"

        private const val SQL_CREATE_TABLE = """
            CREATE TABLE $TABLE_VISITAS (
                $COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                $COLUMN_RUT TEXT NOT NULL,
                $COLUMN_NOMBRE TEXT NOT NULL,
                $COLUMN_APELLIDO TEXT NOT NULL,
                $COLUMN_FECHA_HORA_INGRESO TEXT NOT NULL,
                $COLUMN_DEPARTAMENTO_DESTINO TEXT NOT NULL,
                $COLUMN_FECHA_HORA_SALIDA TEXT
            )
        """

        private const val SQL_DROP_TABLE = "DROP TABLE IF EXISTS $TABLE_VISITAS"
    }

    /**
     * Crea la tabla de visitas cuando la base de datos se genera por primera vez.
     */
    override fun onCreate(db: SQLiteDatabase) {
        Log.i(TAG, "Creando tabla $TABLE_VISITAS")
        db.execSQL(SQL_CREATE_TABLE)
        Log.i(TAG, "Tabla $TABLE_VISITAS creada exitosamente")
    }

    /**
     * Actualiza la base de datos eliminando y recreando la tabla.
     */
    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        Log.i(TAG, "Actualizando BD de version $oldVersion a $newVersion")
        db.execSQL(SQL_DROP_TABLE)
        onCreate(db)
    }
}
