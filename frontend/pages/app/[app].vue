<template>
  <q-page-container>
    <q-page style="background-color: #222">
      {{ appName }}
      <common-container>
        <div class="q-pt-md">
          <app-card></app-card></div></common-container
    ></q-page>
  </q-page-container>
</template>

<script setup>
const route = useRoute();
const appName = route.params.app;
// TODO: Fetchdata from API via store
// TODO: Then Pass all data from here to app-app-card
</script>
