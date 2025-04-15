<template>
  <q-card v-ripple class="card" style="width: 350px; margin-bottom: 30px">
    <q-card-section>
      <q-img
        :src="props.app.images?.[0]?.feature_image"
        :alt="props.app.name"
        class="card-image"
      />
    </q-card-section>
    <q-card-section class="q-pt-none">
      <div class="card-content">
        <div style="display: flex; row-gap: 1px">
          <img
            :src="props.app.logo"
            spinner-color="white"
            class="rounded-borders"
            style="height: 60px; max-width: 60px"
          />
          <div style="display: flex; flex-direction: column; margin-left: 10px">
            <a style="font-size: 17px; font-weight: 700">{{
              props.app.name
            }}</a>
            <a>{{ props.app.sub_name }}</a>
            <a>Users: {{ props.app.users_count }}</a>
          </div>
        </div>
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
const props = defineProps({
  app: Object,
});
</script>

<style scoped>
.card {
  /* color: black; */
  border-radius: 5px;
  background-color: #222;
}

.card:hover {
  background-color: #b8b4b4;
  color: white;
}

.card-image {
  border-top-left-radius: 8px;
  border-top-right-radius: 8px;
  width: 100%;
  object-fit: cover;
  height: 200px;
}
</style>
