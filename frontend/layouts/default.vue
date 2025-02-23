<template>
  <q-layout>
    <common-navbar></common-navbar>

    <slot> </slot>

    <common-footer></common-footer>
  </q-layout>
</template>

<script setup>
import { onMounted } from "vue";
import { useAccountStore } from "@/store/accounts";

const accountStore = useAccountStore();

onMounted(() => {
  const accessToken = localStorage.getItem("accessToken");
  if (accessToken) {
    const refreshToken = localStorage.getItem("refreshToken");

    if (refreshToken) {
      accountStore.setTokens(accessToken, refreshToken);
    }
  }
});
</script>

<style>
:root {
  --q-primary: var(--text-White);
  --q-secondary: var(--text-Black);
}
</style>
