<!-- AppCard.vue -->
<template>
    <q-card class="card" style="width: 350px; margin-right: 20px;margin-bottom: 30px;">
      <q-card-section>
        <q-img
          :src="app.imageUrl"
          :alt="app.altText"
          class="card-image"
        />
      </q-card-section>
      <q-card-section class="q-pt-none">
        <div class="card-content">
          <div style="display: flex; row-gap: 1px;">
            <img
              :src="app.logoUrl"
              spinner-color="white"
              class="rounded-borders"
              style="height: 60px; max-width: 60px;"
            />
            <div style="display: flex; flex-direction: column; margin-left: 10px;">
              <a style="font-size: 17px; font-weight: 700;">{{ app.name }}</a>
              <a>{{ app.description }}</a>
              <a>{{ app.rating }}</a>
            </div>
          </div>
        </div>
      </q-card-section>
    </q-card>
  </template>
  
  <script setup>
  import { defineProps } from 'vue';
  
  const props = defineProps({
    app: Object,
  });
  </script>
  
  <style scoped>
  .card {
    background-color: #222;
    border-radius: 5px;
  }

  .card:hover{
  background-color: #2c2525;
  }
  
  .card-image {
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    width: 100%;
    object-fit: cover;
    height: 200px;
  }
  </style>
  