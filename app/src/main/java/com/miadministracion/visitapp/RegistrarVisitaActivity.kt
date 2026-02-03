package com.miadministracion.visitapp

import android.os.Bundle
import android.util.Log
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import com.google.android.material.button.MaterialButton
import com.google.android.material.textfield.TextInputEditText
import com.google.android.material.textfield.TextInputLayout
import com.miadministracion.visitapp.database.VisitaRepository
import com.miadministracion.visitapp.entities.Visita
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * Activity para registrar una nueva visita en el sistema.
 *
 * Presenta un formulario con campos para RUT, nombre, apellido y departamento destino.
 * La fecha y hora de ingreso se registran automaticamente al confirmar.
 * Incluye validaciones de campos vacios y un AlertDialog de confirmacion.
 */
class RegistrarVisitaActivity : AppCompatActivity() {

    companion object {
        private const val TAG = "RegistrarVisitaActivity"
        private const val DATE_FORMAT = "dd/MM/yyyy HH:mm"
    }

    private lateinit var tilRut: TextInputLayout
    private lateinit var tilNombre: TextInputLayout
    private lateinit var tilApellido: TextInputLayout
    private lateinit var tilDepartamento: TextInputLayout
    private lateinit var etRut: TextInputEditText
    private lateinit var etNombre: TextInputEditText
    private lateinit var etApellido: TextInputEditText
    private lateinit var etDepartamento: TextInputEditText
    private lateinit var btnRegistrar: MaterialButton
    private lateinit var repository: VisitaRepository

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_registrar_visita)
        Log.i(TAG, "onCreate: Iniciando formulario de registro")

        supportActionBar?.setDisplayHomeAsUpEnabled(true)

        repository = VisitaRepository(this)
        inicializarVistas()
        configurarBotonRegistrar()
    }

    /**
     * Inicializa las referencias a las vistas del formulario.
     */
    private fun inicializarVistas() {
        tilRut = findViewById(R.id.tilRut)
        tilNombre = findViewById(R.id.tilNombre)
        tilApellido = findViewById(R.id.tilApellido)
        tilDepartamento = findViewById(R.id.tilDepartamento)
        etRut = findViewById(R.id.etRut)
        etNombre = findViewById(R.id.etNombre)
        etApellido = findViewById(R.id.etApellido)
        etDepartamento = findViewById(R.id.etDepartamento)
        btnRegistrar = findViewById(R.id.btnRegistrar)
        Log.d(TAG, "Vistas inicializadas")
    }

    /**
     * Configura el listener del boton de registro para validar campos
     * y mostrar el dialogo de confirmacion.
     */
    private fun configurarBotonRegistrar() {
        btnRegistrar.setOnClickListener {
            Log.d(TAG, "Boton registrar presionado")
            if (validarCampos()) {
                mostrarDialogoConfirmacion()
            }
        }
    }

    /**
     * Valida que todos los campos del formulario contengan datos.
     *
     * @return true si todos los campos son validos, false si hay alguno vacio.
     */
    private fun validarCampos(): Boolean {
        var esValido = true

        tilRut.error = null
        tilNombre.error = null
        tilApellido.error = null
        tilDepartamento.error = null

        if (etRut.text.isNullOrBlank()) {
            tilRut.error = getString(R.string.error_rut_vacio)
            esValido = false
        }
        if (etNombre.text.isNullOrBlank()) {
            tilNombre.error = getString(R.string.error_nombre_vacio)
            esValido = false
        }
        if (etApellido.text.isNullOrBlank()) {
            tilApellido.error = getString(R.string.error_apellido_vacio)
            esValido = false
        }
        if (etDepartamento.text.isNullOrBlank()) {
            tilDepartamento.error = getString(R.string.error_departamento_vacio)
            esValido = false
        }

        Log.d(TAG, "Validacion de campos: $esValido")
        return esValido
    }

    /**
     * Muestra un AlertDialog de confirmacion con los datos ingresados.
     * Al confirmar, procede con el registro de la visita.
     */
    private fun mostrarDialogoConfirmacion() {
        val rut = etRut.text.toString().trim()
        val nombre = etNombre.text.toString().trim()
        val apellido = etApellido.text.toString().trim()
        val departamento = etDepartamento.text.toString().trim()

        val mensaje = getString(R.string.dialog_mensaje_confirmar, rut, nombre, apellido, departamento)

        AlertDialog.Builder(this)
            .setTitle(getString(R.string.dialog_titulo_confirmar))
            .setMessage(mensaje)
            .setPositiveButton(getString(R.string.dialog_confirmar)) { _, _ ->
                registrarVisita(rut, nombre, apellido, departamento)
            }
            .setNegativeButton(getString(R.string.dialog_cancelar), null)
            .show()

        Log.d(TAG, "Dialogo de confirmacion mostrado")
    }

    /**
     * Registra la visita en la base de datos con la fecha/hora actual de ingreso.
     *
     * @param rut RUT del visitante.
     * @param nombre Nombre del visitante.
     * @param apellido Apellido del visitante.
     * @param departamento Departamento destino.
     */
    private fun registrarVisita(rut: String, nombre: String, apellido: String, departamento: String) {
        try {
            val sdf = SimpleDateFormat(DATE_FORMAT, Locale.getDefault())
            val fechaHoraIngreso = sdf.format(Date())

            val visita = Visita(
                rut = rut,
                nombre = nombre,
                apellido = apellido,
                fechaHoraIngreso = fechaHoraIngreso,
                departamentoDestino = departamento
            )

            val id = repository.insertar(visita)
            if (id > 0) {
                Log.i(TAG, "Visita registrada exitosamente con ID: $id")
                Toast.makeText(this, getString(R.string.msg_visita_registrada), Toast.LENGTH_SHORT).show()
                finish()
            } else {
                Log.e(TAG, "Error: insertar retorno ID=$id")
                Toast.makeText(this, getString(R.string.msg_error_registro), Toast.LENGTH_SHORT).show()
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error al registrar visita: ${e.message}", e)
            Toast.makeText(this, getString(R.string.msg_error_registro), Toast.LENGTH_SHORT).show()
        }
    }

    override fun onSupportNavigateUp(): Boolean {
        finish()
        return true
    }
}
