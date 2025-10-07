<script setup lang="ts"></script>

<template>
  <div class="min-h-screen flex flex-col bg-gray-50 text-gray-900">
    <HeaderBar />

    <main class="flex-1">
      <div class="container mx-auto px-4 md:px-6 py-6">
        <slot />
      </div>
    </main>

    <FooterBar />
  </div>
</template>