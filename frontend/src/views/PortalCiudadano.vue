<template>
  <div class="max-w-3xl mx-auto space-y-8">
    <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">Ingresa tu Trámite</h1>
        <p class="text-gray-500">Completa el formulario para registrar tu solicitud en la municipalidad.</p>
      </div>

      <form @submit.prevent="submitTramite" class="space-y-6">
        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-1">Nombre / Tipo de Trámite</label>
          <input 
            v-model="form.tipo_tramite" 
            type="text" 
            required
            class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all outline-none"
            placeholder="Ej: Solicito licencia de funcionamiento..."
          >
          <p class="text-xs text-gray-400 mt-1">Este texto nos ayudará a priorizar tu atención inteligentemente.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-semibold text-gray-700 mb-1">Dependencia (Opcional)</label>
            <input 
              v-model="form.dependencia_responsable" 
              type="text" 
              class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all outline-none"
              placeholder="Ej: Gerencia de Rentas"
            >
          </div>
          <div>
            <label class="block text-sm font-semibold text-gray-700 mb-1">Área Destino (Opcional)</label>
            <input 
              v-model="form.area_destino" 
              type="text" 
              class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all outline-none"
              placeholder="Ej: Mesa de Partes"
            >
          </div>
        </div>

        <button 
          type="submit" 
          :disabled="isSubmitting"
          class="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-4 rounded-xl shadow-lg hover:shadow-xl transition-all transform hover:-translate-y-0.5 disabled:opacity-70 disabled:cursor-not-allowed"
        >
          <span v-if="isSubmitting">Enviando...</span>
          <span v-else>Registrar Trámite</span>
        </button>
      </form>

      <div v-if="successMessage" class="mt-6 p-4 bg-green-50 text-green-800 rounded-lg border border-green-200 flex items-center gap-3">
        <svg class="w-6 h-6 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
        <div>
          <p class="font-bold">¡Trámite registrado con éxito!</p>
          <p class="text-sm mt-1">{{ successMessage }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const form = ref({
  tipo_tramite: '',
  dependencia_responsable: '',
  area_destino: ''
})

const isSubmitting = ref(false)
const successMessage = ref('')

const submitTramite = async () => {
  isSubmitting.value = true
  successMessage.value = ''
  
  try {
    const response = await axios.post('http://localhost:8000/api/tramites/', form.value)
    successMessage.value = `Tu ID de seguimiento es: ${response.data.id_tramite}. Prioridad asignada: ${response.data.prioridad}`
    form.value.tipo_tramite = ''
    form.value.dependencia_responsable = ''
    form.value.area_destino = ''
  } catch (error) {
    console.error('Error al registrar', error)
    alert('Ocurrió un error al registrar el trámite. Por favor intenta de nuevo.')
  } finally {
    isSubmitting.value = false
  }
}
</script>
