package com.miadministracion.visitapp.entities

/**
 * Data class que representa una visita registrada en el edificio/condominio.
 *
 * @property id Identificador unico de la visita (autoincremental en BD).
 * @property rut RUT del visitante.
 * @property nombre Nombre del visitante.
 * @property apellido Apellido del visitante.
 * @property fechaHoraIngreso Fecha y hora de ingreso formateada como String.
 * @property departamentoDestino Departamento o casa de destino.
 * @property fechaHoraSalida Fecha y hora de salida (null si aun no sale).
 */
data class Visita(
    val id: Long = 0,
    val rut: String,
    val nombre: String,
    val apellido: String,
    val fechaHoraIngreso: String,
    val departamentoDestino: String,
    val fechaHoraSalida: String? = null
)
