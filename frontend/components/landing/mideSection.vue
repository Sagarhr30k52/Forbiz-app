<template>
    <div class="card-container">
      <q-card
        v-for="(card, index) in cards"
        :key="index"
        class="card"
        style="width: 300px;"
      >
        <q-card-section>
          <q-img
            :src="card.image"
            :alt="card.altText"
             class="card-image"
          />
        </q-card-section>
  
        <q-card-section class="q-pt-none">
          <q-card-title>{{ card.altText }}</q-card-title>
        </q-card-section>
      </q-card>
    </div>
  </template>
  
  <script>
  import { ref } from 'vue';
  
  export default {
    setup() {
      const cards = ref([
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
          },
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
          },
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
          },
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
          },
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
            description: 'Combine Quasar with Nuxt.js to create high-performance, SSR-enabled applications seamlessly.'
          },
          {
            image: 'https://assets.ajio.com/medias/sys_master/root/20230914/gi0z/65032977afa4cf41f5e52e20/-473Wx593H-469490414-navyblue-MODEL.jpg',
            altText: 'look fantastick',
          }
        ]);
  
      return {
        cards
      };
    }
  };
  </script>
  
  <style scoped>
  .card-container {
    display: flex;
    overflow-x: auto;
    flex-wrap: nowrap;
    padding: 10px;
  }
  
  .card {
    margin-right: 20px;
    flex: 0 0 auto;
    width: 300px;
  }
  
  .card:last-child {
    margin-right: 0;
  }
  
  .card-image {
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    width: 100%;
    object-fit: cover;
    height: 200px;
  }
  </style>
  