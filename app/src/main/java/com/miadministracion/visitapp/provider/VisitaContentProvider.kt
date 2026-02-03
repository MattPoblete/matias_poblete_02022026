package com.miadministracion.visitapp.provider

import android.content.ContentProvider
import android.content.ContentUris
import android.content.ContentValues
import android.content.UriMatcher
import android.database.Cursor
import android.net.Uri
import android.util.Log
import com.miadministracion.visitapp.database.DatabaseHelper

/**
 * ContentProvider que expone los datos de visitas para ser compartidos
 * con otras aplicaciones del dispositivo.
 *
 * URI base: content://com.miadministracion.visitapp.provider/visitas
 *
 * Soporta operaciones CRUD completas sobre la tabla de visitas,
 * permitiendo tanto acceso a la coleccion completa como a registros individuales.
 */
class VisitaContentProvider : ContentProvider() {

    companion object {
        private const val TAG = "VisitaContentProvider"

        /** Autoridad del ContentProvider */
        const val AUTHORITY = "com.miadministracion.visitapp.provider"

        /** URI base para acceder a las visitas */
        val CONTENT_URI: Uri = Uri.parse("content://$AUTHORITY/${DatabaseHelper.TABLE_VISITAS}")

        /** Codigo UriMatcher para la coleccion de visitas */
        private const val VISITAS = 1

        /** Codigo UriMatcher para una visita individual */
        private const val VISITA_ID = 2

        /** MIME type para la coleccion de visitas */
        private const val MIME_COLLECTION =
            "vnd.android.cursor.dir/vnd.$AUTHORITY.${DatabaseHelper.TABLE_VISITAS}"

        /** MIME type para una visita individual */
        private const val MIME_ITEM =
            "vnd.android.cursor.item/vnd.$AUTHORITY.${DatabaseHelper.TABLE_VISITAS}"

        private val uriMatcher = UriMatcher(UriMatcher.NO_MATCH).apply {
            addURI(AUTHORITY, DatabaseHelper.TABLE_VISITAS, VISITAS)
            addURI(AUTHORITY, "${DatabaseHelper.TABLE_VISITAS}/#", VISITA_ID)
        }
    }

    private lateinit var dbHelper: DatabaseHelper

    /**
     * Inicializa el ContentProvider creando la instancia del DatabaseHelper.
     *
     * @return true si la inicializacion fue exitosa.
     */
    override fun onCreate(): Boolean {
        Log.i(TAG, "Inicializando VisitaContentProvider")
        dbHelper = DatabaseHelper(context!!)
        return true
    }

    /**
     * Consulta registros de visitas.
     *
     * @param uri URI de la consulta (coleccion o item individual).
     * @param projection Columnas a retornar (null para todas).
     * @param selection Clausula WHERE.
     * @param selectionArgs Argumentos para la clausula WHERE.
     * @param sortOrder Orden de los resultados.
     * @return Cursor con los resultados de la consulta.
     */
    override fun query(
        uri: Uri,
        projection: Array<out String>?,
        selection: String?,
        selectionArgs: Array<out String>?,
        sortOrder: String?
    ): Cursor? {
        val db = dbHelper.readableDatabase
        val cursor: Cursor? = when (uriMatcher.match(uri)) {
            VISITAS -> {
                Log.d(TAG, "Query: todas las visitas")
                db.query(
                    DatabaseHelper.TABLE_VISITAS,
                    projection?.let { Array(it.size) { i -> it[i] } },
                    selection,
                    selectionArgs?.let { Array(it.size) { i -> it[i] } },
                    null,
                    null,
                    sortOrder ?: "${DatabaseHelper.COLUMN_FECHA_HORA_INGRESO} DESC"
                )
            }
            VISITA_ID -> {
                val id = ContentUris.parseId(uri)
                Log.d(TAG, "Query: visita con ID=$id")
                db.query(
                    DatabaseHelper.TABLE_VISITAS,
                    projection?.let { Array(it.size) { i -> it[i] } },
                    "${DatabaseHelper.COLUMN_ID} = ?",
                    arrayOf(id.toString()),
                    null,
                    null,
                    sortOrder
                )
            }
            else -> {
                Log.e(TAG, "URI desconocida: $uri")
                throw IllegalArgumentException("URI desconocida: $uri")
            }
        }
        cursor?.setNotificationUri(context?.contentResolver, uri)
        return cursor
    }

    /**
     * Retorna el MIME type correspondiente a la URI proporcionada.
     */
    override fun getType(uri: Uri): String {
        return when (uriMatcher.match(uri)) {
            VISITAS -> MIME_COLLECTION
            VISITA_ID -> MIME_ITEM
            else -> throw IllegalArgumentException("URI desconocida: $uri")
        }
    }

    /**
     * Inserta un nuevo registro de visita.
     *
     * @param uri URI de la coleccion de visitas.
     * @param values Valores a insertar.
     * @return URI del nuevo registro insertado.
     */
    override fun insert(uri: Uri, values: ContentValues?): Uri? {
        if (uriMatcher.match(uri) != VISITAS) {
            throw IllegalArgumentException("URI invalida para insercion: $uri")
        }
        val db = dbHelper.writableDatabase
        val id = db.insert(DatabaseHelper.TABLE_VISITAS, null, values)
        return if (id > 0) {
            Log.i(TAG, "Insert: visita creada con ID=$id")
            val newUri = ContentUris.withAppendedId(CONTENT_URI, id)
            context?.contentResolver?.notifyChange(newUri, null)
            newUri
        } else {
            Log.e(TAG, "Error al insertar visita")
            null
        }
    }

    /**
     * Elimina registros de visitas.
     *
     * @param uri URI de la coleccion o de un item individual.
     * @param selection Clausula WHERE.
     * @param selectionArgs Argumentos para la clausula WHERE.
     * @return Numero de filas eliminadas.
     */
    override fun delete(uri: Uri, selection: String?, selectionArgs: Array<out String>?): Int {
        val db = dbHelper.writableDatabase
        val rowsDeleted = when (uriMatcher.match(uri)) {
            VISITAS -> {
                Log.d(TAG, "Delete: multiple visitas")
                db.delete(
                    DatabaseHelper.TABLE_VISITAS,
                    selection,
                    selectionArgs?.let { Array(it.size) { i -> it[i] } }
                )
            }
            VISITA_ID -> {
                val id = ContentUris.parseId(uri)
                Log.d(TAG, "Delete: visita con ID=$id")
                db.delete(
                    DatabaseHelper.TABLE_VISITAS,
                    "${DatabaseHelper.COLUMN_ID} = ?",
                    arrayOf(id.toString())
                )
            }
            else -> throw IllegalArgumentException("URI desconocida: $uri")
        }
        if (rowsDeleted > 0) {
            context?.contentResolver?.notifyChange(uri, null)
        }
        Log.i(TAG, "Filas eliminadas: $rowsDeleted")
        return rowsDeleted
    }

    /**
     * Actualiza registros de visitas.
     *
     * @param uri URI de la coleccion o de un item individual.
     * @param values Valores a actualizar.
     * @param selection Clausula WHERE.
     * @param selectionArgs Argumentos para la clausula WHERE.
     * @return Numero de filas actualizadas.
     */
    override fun update(
        uri: Uri,
        values: ContentValues?,
        selection: String?,
        selectionArgs: Array<out String>?
    ): Int {
        val db = dbHelper.writableDatabase
        val rowsUpdated = when (uriMatcher.match(uri)) {
            VISITAS -> {
                Log.d(TAG, "Update: multiple visitas")
                db.update(
                    DatabaseHelper.TABLE_VISITAS,
                    values,
                    selection,
                    selectionArgs?.let { Array(it.size) { i -> it[i] } }
                )
            }
            VISITA_ID -> {
                val id = ContentUris.parseId(uri)
                Log.d(TAG, "Update: visita con ID=$id")
                db.update(
                    DatabaseHelper.TABLE_VISITAS,
                    values,
                    "${DatabaseHelper.COLUMN_ID} = ?",
                    arrayOf(id.toString())
                )
            }
            else -> throw IllegalArgumentException("URI desconocida: $uri")
        }
        if (rowsUpdated > 0) {
            context?.contentResolver?.notifyChange(uri, null)
        }
        Log.i(TAG, "Filas actualizadas: $rowsUpdated")
        return rowsUpdated
    }
}
