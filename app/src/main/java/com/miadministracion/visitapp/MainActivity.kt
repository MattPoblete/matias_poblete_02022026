package com.miadministracion.visitapp

import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.view.View
import android.widget.ListView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import com.google.android.material.floatingactionbutton.FloatingActionButton
import com.miadministracion.visitapp.adapters.VisitaAdapter
import com.miadministracion.visitapp.database.VisitaRepository
import com.miadministracion.visitapp.entities.Visita
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * Activity principal que muestra la lista de visitas registradas.
 *
 * Permite agregar nuevas visitas mediante un FAB. Cada item de la lista
 * incluye botones para registrar salida, compartir datos o eliminar la visita.
 * La lista se recarga automaticamente en onResume para reflejar cambios.
 */
class MainActivity : AppCompatActivity(), VisitaAdapter.OnVisitaActionListener {

    companion object {
        private const val TAG = "MainActivity"
        private const val DATE_FORMAT = "dd/MM/yyyy HH:mm"
    }

    private lateinit var lvVisitas: ListView
    private lateinit var tvListaVacia: TextView
    private lateinit var fabAgregar: FloatingActionButton
    private lateinit var adapter: VisitaAdapter
    private lateinit var repository: VisitaRepository
    private var visitas = mutableListOf<Visita>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        Log.i(TAG, "onCreate: Iniciando MainActivity")

        repository = VisitaRepository(this)
        inicializarVistas()
        configurarListView()
        configurarFAB()
    }

    /**
     * Inicializa las referencias a las vistas del layout principal.
     */
    private fun inicializarVistas() {
        lvVisitas = findViewById(R.id.lvVisitas)
        tvListaVacia = findViewById(R.id.tvListaVacia)
        fabAgregar = findViewById(R.id.fabAgregar)
        Log.d(TAG, "Vistas inicializadas")
    }

    /**
     * Configura el ListView con el adaptador personalizado.
     */
    private fun configurarListView() {
        adapter = VisitaAdapter(this, visitas, this)
        lvVisitas.adapter = adapter
        Log.d(TAG, "ListView configurado con adapter")
    }

    /**
     * Configura el FloatingActionButton para navegar al formulario de registro.
     */
    private fun configurarFAB() {
        fabAgregar.setOnClickListener {
            Log.d(TAG, "FAB presionado, abriendo RegistrarVisitaActivity")
            val intent = Intent(this, RegistrarVisitaActivity::class.java)
            startActivity(intent)
        }
    }

    /**
     * Recarga la lista de visitas desde la base de datos cada vez que
     * la Activity vuelve al primer plano.
     */
    override fun onResume() {
        super.onResume()
        cargarVisitas()
    }

    /**
     * Obtiene todas las visitas del repositorio y actualiza el adaptador.
     * Muestra u oculta el mensaje de lista vacia segun corresponda.
     */
    private fun cargarVisitas() {
        try {
            val listaVisitas = repository.obtenerTodas()
            adapter.actualizarVisitas(listaVisitas)

            if (listaVisitas.isEmpty()) {
                tvListaVacia.visibility = View.VISIBLE
                lvVisitas.visibility = View.GONE
            } else {
                tvListaVacia.visibility = View.GONE
                lvVisitas.visibility = View.VISIBLE
            }

            Log.i(TAG, "Visitas cargadas: ${listaVisitas.size}")
        } catch (e: Exception) {
            Log.e(TAG, "Error al cargar visitas: ${e.message}", e)
        }
    }

    // ---- OnVisitaActionListener ----

    /**
     * Registra la fecha y hora de salida de una visita.
     * Si la visita ya tiene salida registrada, muestra un mensaje informativo.
     */
    override fun onRegistrarSalida(visita: Visita) {
        if (visita.fechaHoraSalida != null) {
            Toast.makeText(this, getString(R.string.msg_ya_tiene_salida), Toast.LENGTH_SHORT).show()
            Log.d(TAG, "Visita ID=${visita.id} ya tiene salida registrada")
            return
        }

        try {
            val sdf = SimpleDateFormat(DATE_FORMAT, Locale.getDefault())
            val fechaHoraSalida = sdf.format(Date())
            val filas = repository.actualizarSalida(visita.id, fechaHoraSalida)

            if (filas > 0) {
                Toast.makeText(this, getString(R.string.msg_salida_registrada), Toast.LENGTH_SHORT).show()
                Log.i(TAG, "Salida registrada para visita ID=${visita.id}")
                cargarVisitas()
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error al registrar salida: ${e.message}", e)
        }
    }

    /**
     * Comparte los datos de una visita con otras aplicaciones mediante un Intent.
     */
    override fun onCompartir(visita: Visita) {
        val estado = if (visita.fechaHoraSalida != null) {
            getString(R.string.estado_salida, visita.fechaHoraSalida)
        } else {
            getString(R.string.estado_en_edificio)
        }

        val texto = getString(
            R.string.compartir_texto,
            visita.rut,
            visita.nombre,
            visita.apellido,
            visita.departamentoDestino,
            visita.fechaHoraIngreso,
            estado
        )

        val intent = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_TEXT, texto)
        }
        startActivity(Intent.createChooser(intent, getString(R.string.compartir_titulo)))
        Log.i(TAG, "Compartiendo visita ID=${visita.id}")
    }

    /**
     * Muestra un AlertDialog de confirmacion antes de eliminar una visita.
     */
    override fun onEliminar(visita: Visita) {
        AlertDialog.Builder(this)
            .setTitle(getString(R.string.dialog_titulo_eliminar))
            .setMessage(getString(R.string.dialog_mensaje_eliminar))
            .setPositiveButton(getString(R.string.dialog_eliminar)) { _, _ ->
                eliminarVisita(visita)
            }
            .setNegativeButton(getString(R.string.dialog_cancelar), null)
            .show()
        Log.d(TAG, "Dialogo de eliminacion mostrado para visita ID=${visita.id}")
    }

    /**
     * Elimina una visita de la base de datos y recarga la lista.
     */
    private fun eliminarVisita(visita: Visita) {
        try {
            val filas = repository.eliminar(visita.id)
            if (filas > 0) {
                Toast.makeText(this, getString(R.string.msg_visita_eliminada), Toast.LENGTH_SHORT).show()
                Log.i(TAG, "Visita eliminada ID=${visita.id}")
                cargarVisitas()
            } else {
                Toast.makeText(this, getString(R.string.msg_error_eliminar), Toast.LENGTH_SHORT).show()
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error al eliminar visita: ${e.message}", e)
            Toast.makeText(this, getString(R.string.msg_error_eliminar), Toast.LENGTH_SHORT).show()
        }
    }
}
