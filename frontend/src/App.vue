<template>
  <div class="min-h-screen bg-gray-50 flex flex-col font-sans">
    <nav class="bg-blue-800 text-white shadow-lg">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <div class="flex items-center gap-4">
            <!-- Icono simulado -->
            <svg class="w-8 h-8 text-blue-300" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"></path></svg>
            <span class="font-bold text-xl tracking-wide">MuniYau - Trámites</span>
          </div>
          <div class="flex space-x-4">
            <router-link to="/" class="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition-colors" active-class="bg-blue-900">Portal Ciudadano</router-link>
            <router-link to="/panel" class="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition-colors" active-class="bg-blue-900">Panel Municipal</router-link>
          </div>
        </div>
      </div>
    </nav>

    <main class="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6 lg:p-8">
      <router-view></router-view>
    </main>

    <footer class="bg-gray-800 text-white text-center py-4 mt-auto">
      <p class="text-sm text-gray-400">© 2026 Municipalidad Provincial de Yau. Todos los derechos reservados.</p>
    </footer>
  </div>
</template>

<script setup>
</script>
