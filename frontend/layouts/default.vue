<template>
  <q-layout>
    <common-navbar></common-navbar>

    <slot> </slot>

    <common-footer></common-footer>
  </q-layout>
</template>

<script setup></script>

<style>
:root {
  --q-primary: var(--text-White);
  --q-secondary: var(--text-Black);
}
</style>
