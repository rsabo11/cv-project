<template>
  <header class="sticky top-0 z-40 bg-white/90 backdrop-blur border-b border-black/5">
    <div class="container mx-auto px-4 md:px-6 h-14 flex items-center justify-between">
      <NuxtLink to="/" class="font-semibold tracking-tight">CV-Maker</NuxtLink>

      <nav class="hidden sm:flex items-center gap-4 text-sm">
        <NuxtLink to="/" class="text-gray-600 hover:text-gray-900">Vorlagen</NuxtLink>
        <!-- <NuxtLink to="/builder" class="text-gray-600 hover:text-gray-900">Erstellen</NuxtLink> -->
        <NuxtLink to="/about" class="text-gray-600 hover:text-gray-900">Blog</NuxtLink>
      </nav>
    </div>
  </header>
</template>