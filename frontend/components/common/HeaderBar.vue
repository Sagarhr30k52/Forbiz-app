<template>
  <header class="q-pa-md bg-color-1">
    <q-card class="border-radius shadow text-dark">
      <!-- desktop screen -->
      <q-card-section class="gt-sm" horizontal>
        <!-- <slot name="header-button"></slot> -->
      </q-card-section>

      <!-- mobile screen -->
      <q-card-section class="lt-md">
        <div class="row">
          <div class="col-12 flex justify-between">
            <!-- <slot name="header-button"></slot> -->
          </div>
          <div class="col-12 q-mt-md"></div>
        </div>
      </q-card-section>
    </q-card>
  </header>
</template>

<script setup>
</script>

<style scoped>
</style>
