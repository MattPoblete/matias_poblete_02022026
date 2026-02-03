package com.miadministracion.visitapp.adapters

import android.content.Context
import android.util.Log
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.BaseAdapter
import android.widget.ImageButton
import android.widget.TextView
import androidx.core.content.ContextCompat
import com.miadministracion.visitapp.R
import com.miadministracion.visitapp.entities.Visita

/**
 * Adaptador personalizado para mostrar visitas en un ListView.
 *
 * Utiliza el patron ViewHolder para optimizar el rendimiento del scroll
 * reutilizando las vistas de cada item de la lista. Incluye botones de accion
 * para registrar salida, compartir y eliminar cada visita.
 *
 * @param context Contexto de la actividad.
 * @param visitas Lista mutable de visitas a mostrar.
 * @param listener Listener para manejar las acciones sobre cada visita.
 */
class VisitaAdapter(
    private val context: Context,
    private var visitas: MutableList<Visita>,
    private val listener: OnVisitaActionListener
) : BaseAdapter() {

    companion object {
        private const val TAG = "VisitaAdapter"
    }

    /**
     * Interfaz para delegar las acciones de cada visita a la Activity.
     */
    interface OnVisitaActionListener {
        fun onRegistrarSalida(visita: Visita)
        fun onCompartir(visita: Visita)
        fun onEliminar(visita: Visita)
    }

    /**
     * ViewHolder privado que almacena las referencias a las vistas de cada item
     * para evitar llamadas repetidas a findViewById.
     */
    private class ViewHolder {
        lateinit var tvRut: TextView
        lateinit var tvNombreCompleto: TextView
        lateinit var tvDepartamento: TextView
        lateinit var tvIngreso: TextView
        lateinit var tvEstado: TextView
        lateinit var btnSalida: ImageButton
        lateinit var btnCompartir: ImageButton
        lateinit var btnEliminar: ImageButton
    }

    override fun getCount(): Int = visitas.size

    override fun getItem(position: Int): Visita = visitas[position]

    override fun getItemId(position: Int): Long = visitas[position].id

    /**
     * Construye o reutiliza la vista para cada item de la lista.
     *
     * Si convertView es null, infla el layout y crea un nuevo ViewHolder.
     * Si ya existe, reutiliza el ViewHolder almacenado en el tag.
     */
    override fun getView(position: Int, convertView: View?, parent: ViewGroup?): View {
        val view: View
        val holder: ViewHolder

        if (convertView == null) {
            view = LayoutInflater.from(context).inflate(R.layout.item_visita, parent, false)
            holder = ViewHolder()
            holder.tvRut = view.findViewById(R.id.tvRut)
            holder.tvNombreCompleto = view.findViewById(R.id.tvNombreCompleto)
            holder.tvDepartamento = view.findViewById(R.id.tvDepartamento)
            holder.tvIngreso = view.findViewById(R.id.tvIngreso)
            holder.tvEstado = view.findViewById(R.id.tvEstado)
            holder.btnSalida = view.findViewById(R.id.btnSalida)
            holder.btnCompartir = view.findViewById(R.id.btnCompartir)
            holder.btnEliminar = view.findViewById(R.id.btnEliminar)
            view.tag = holder
            Log.d(TAG, "Creando nueva vista para posicion $position")
        } else {
            view = convertView
            holder = view.tag as ViewHolder
        }

        val visita = getItem(position)
        holder.tvRut.text = visita.rut
        holder.tvNombreCompleto.text = "${visita.nombre} ${visita.apellido}"
        holder.tvDepartamento.text = visita.departamentoDestino
        holder.tvIngreso.text = context.getString(R.string.estado_ingreso, visita.fechaHoraIngreso)

        if (visita.fechaHoraSalida != null) {
            holder.tvEstado.text = context.getString(R.string.estado_salida, visita.fechaHoraSalida)
            holder.tvEstado.setTextColor(ContextCompat.getColor(context, R.color.estado_salida))
            holder.btnSalida.alpha = 0.3f
            holder.btnSalida.isEnabled = false
        } else {
            holder.tvEstado.text = context.getString(R.string.estado_en_edificio)
            holder.tvEstado.setTextColor(ContextCompat.getColor(context, R.color.estado_en_edificio))
            holder.btnSalida.alpha = 1.0f
            holder.btnSalida.isEnabled = true
        }

        holder.btnSalida.setOnClickListener {
            Log.d(TAG, "Boton salida presionado para visita ID=${visita.id}")
            listener.onRegistrarSalida(visita)
        }
        holder.btnCompartir.setOnClickListener {
            Log.d(TAG, "Boton compartir presionado para visita ID=${visita.id}")
            listener.onCompartir(visita)
        }
        holder.btnEliminar.setOnClickListener {
            Log.d(TAG, "Boton eliminar presionado para visita ID=${visita.id}")
            listener.onEliminar(visita)
        }

        return view
    }

    /**
     * Actualiza la lista de visitas y notifica al adapter para refrescar la vista.
     *
     * @param nuevasVisitas Nueva lista de visitas a mostrar.
     */
    fun actualizarVisitas(nuevasVisitas: List<Visita>) {
        visitas.clear()
        visitas.addAll(nuevasVisitas)
        notifyDataSetChanged()
        Log.d(TAG, "Lista actualizada con ${visitas.size} visitas")
    }
}
