<template>
  <q-card
    v-ripple
    class="card text-white q-pa-sm q-pt-lg text-center cursor-pointer q-hoverable"
    @click="navigateToApp"
    style="width: 350px"
  >
    <q-card-section>
      <q-img
        :src="props.app.logo"
        :alt="props.app.name"
        style="height: 7rem; max-width: 7rem"
      />
    </q-card-section>
    <q-card-section class="q-pt-none">
      <div class="card-content">
        <h6 class="text-h6 text-bold q-my-none">{{ props.app.name }}</h6>
        <p>{{ props.app.description }}</p>
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
const props = defineProps({
  app: Object,
});

const navigateToApp = () => {
  navigateTo("/category/" + props.app.id);
};
</script>

<style scoped>
.card {
  background-color: #222;
  border-radius: 5px;
}

.card:hover {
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
