<template>
  <q-page-container>
    <q-page>

    <!-- Store access -->
      <!-- {{ mainStore.egList }} -->
      <!-- <input v-model="newVar" /> -->
      <!-- <button @click="mainStore.addValueToEGList(newVar)">+</button> -->
    </q-page>
  </q-page-container>
</template>

<script setup>
import { useMainStore } from '~/store/main'

const mainStore = useMainStore()

const newVar = ref('');

console.log("to access newVar data in script => ", newVar.value, mainStore.egList);


</script>

<style lang="scss" scoped>

</style>