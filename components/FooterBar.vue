<script setup lang="ts">
const year = new Date().getFullYear()
</script>

<template>
  <footer class="border-t border-black/5 bg-white">
    <div class="container mx-auto px-4 md:px-6 py-4 text-sm text-gray-600 flex items-center justify-between">
      <p>© {{ year }} CV-Maker</p>
      <nav class="flex items-center gap-4">
        <NuxtLink to="/impressum" class="hover:text-gray-900">Impressum</NuxtLink>
        <NuxtLink to="/privacy" class="hover:text-gray-900">Datenschutz</NuxtLink>
      </nav>
    </div>
  </footer>
</template>