<template>
  <q-btn
    label="Change Theme"
    @click="toggleTheme"
    color="primary"
    text-color="secondary"
    glossy
  />
</template>

<script setup>
// import { useTheme } from "~/composables/useTheme";

const { toggleTheme } = useTheme();
</script>
