<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center mb-8">
      <div>
        <h1 class="text-3xl font-bold text-gray-900">Panel Municipal de Trámites</h1>
        <p class="text-gray-500 mt-1">Gestión y priorización inteligente (Machine Learning)</p>
      </div>
      <button @click="fetchTramites" class="flex items-center gap-2 bg-gray-100 hover:bg-gray-200 text-gray-700 px-4 py-2 rounded-lg transition-colors font-medium">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg>
        Actualizar
      </button>
    </div>

    <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-gray-50 border-b border-gray-200 text-sm font-semibold text-gray-600 uppercase tracking-wider">
              <th class="p-4">ID</th>
              <th class="p-4">Trámite</th>
              <th class="p-4 text-center">Prioridad ML</th>
              <th class="p-4">Estado</th>
              <th class="p-4">Acciones</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-100">
            <tr v-for="tramite in tramites" :key="tramite.id" class="hover:bg-blue-50/50 transition-colors group">
              <td class="p-4 font-mono text-sm text-gray-500">{{ tramite.id_tramite }}</td>
              <td class="p-4">
                <div class="font-medium text-gray-900">{{ tramite.tipo_tramite }}</div>
                <div class="text-xs text-gray-400 mt-1">{{ tramite.dependencia_responsable || 'Sin dependencia' }} &rarr; {{ tramite.area_destino || 'Mesa de Partes' }}</div>
              </td>
              <td class="p-4 text-center">
                <!-- Se asume que prioridad "1" es más alta, o al revés. Ajustar estilos según sea necesario -->
                <span class="inline-flex items-center justify-center w-8 h-8 rounded-full font-bold shadow-sm"
                      :class="getPriorityClass(tramite.prioridad)">
                  {{ tramite.prioridad }}
                </span>
              </td>
              <td class="p-4">
                <span class="px-3 py-1 rounded-full text-xs font-semibold tracking-wide"
                      :class="{
                        'bg-yellow-100 text-yellow-800': tramite.estado === 'Pendiente',
                        'bg-blue-100 text-blue-800': tramite.estado === 'En Proceso',
                        'bg-green-100 text-green-800': tramite.estado === 'Finalizado'
                      }">
                  {{ tramite.estado }}
                </span>
              </td>
              <td class="p-4">
                <select 
                  v-model="tramite.estado" 
                  @change="updateEstado(tramite)"
                  class="bg-gray-50 border border-gray-200 text-gray-700 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2"
                >
                  <option value="Pendiente">Pendiente</option>
                  <option value="En Proceso">En Proceso</option>
                  <option value="Finalizado">Finalizado</option>
                </select>
              </td>
            </tr>
            <tr v-if="tramites.length === 0">
              <td colspan="5" class="p-8 text-center text-gray-500">
                No hay trámites registrados en este momento.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const tramites = ref([])

const fetchTramites = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/tramites/')
    tramites.value = response.data
  } catch (error) {
    console.error('Error fetching tramites', error)
  }
}

const updateEstado = async (tramite) => {
  try {
    await axios.patch(`http://localhost:8000/api/tramites/${tramite.id}/`, {
      estado: tramite.estado
    })
    // Aquí se podría lanzar un Toast Notification (Simulando la alerta al ciudadano)
    alert(`Alerta enviada: El trámite ${tramite.id_tramite} ahora está en estado "${tramite.estado}"`)
  } catch (error) {
    console.error('Error updating tramite', error)
    alert('Hubo un error al actualizar el estado.')
  }
}

const getPriorityClass = (prioridad) => {
  // Asumiendo que números menores son prioridad alta o que hay diferentes categorías.
  // Aquí usamos una escala visual simple.
  const p = parseInt(prioridad)
  if (isNaN(p)) return 'bg-gray-100 text-gray-700'
  if (p <= 3) return 'bg-red-100 text-red-700 border border-red-200'
  if (p <= 10) return 'bg-orange-100 text-orange-700 border border-orange-200'
  return 'bg-green-100 text-green-700 border border-green-200'
}

onMounted(() => {
  fetchTramites()
})
</script>
