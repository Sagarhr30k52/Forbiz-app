<template>
  <q-layout view="hHh lpR lFf" class="bg-color-1">
    <q-page-container>
      <q-page>
        <common-header-bar></common-header-bar>
        <div class="row">
          <div class="col-12 col-md q-pb-md">
            <NuxtLoadingIndicator />
            <slot />
          </div>
        </div>

        <common-footer></common-footer>
      </q-page>
    </q-page-container>
  </q-layout>
</template>

<script setup></script>
