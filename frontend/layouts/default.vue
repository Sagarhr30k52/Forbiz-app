<template>
  <q-layout view="hHh lpR lFf" :class="isDark ? 'bg-grey-10' : 'bg-grey-1'">
    <!-- Mobile Header -->
    <q-header v-if="$q.screen.lt.md" :class="isDark ? 'bg-grey-9' : 'bg-white'" class="q-py-sm">
      <q-toolbar>
        <q-btn
          flat
          dense
          round
          icon="menu"
          :color="isDark ? 'white' : 'grey-8'"
          @click="leftDrawerOpen = !leftDrawerOpen"
        />
        <q-toolbar-title :class="isDark ? 'text-white' : 'text-grey-8'" class="text-center">
          <span style="font-weight: bold; letter-spacing: 2px;">Forbiz</span>
        </q-toolbar-title>
        <q-btn flat dense round icon="search" :color="isDark ? 'white' : 'grey-8'" />
      </q-toolbar>
    </q-header>

    <!-- Mobile Left Drawer (overlay style) -->
    <q-drawer
      v-if="$q.screen.lt.md"
      v-model="leftDrawerOpen"
      side="left"
      overlay
      :width="250"
      :class="isDark ? 'bg-grey-9 text-white' : 'bg-white text-black'"
    >
      <LeftDrawer
        :is-dark="isDark"
        @toggle-theme="toggleTheme"
      />
    </q-drawer>

    <q-page-container>
      <q-page class="flex flex-center" :style="$q.screen.lt.md ? 'min-height: 100vh; padding: 0;' : 'min-height: 100vh; padding: 0 40px;'">
        <!-- Desktop Centered Container -->
        <div v-if="$q.screen.gt.sm" class="row no-wrap" style="width: 100%; max-width: 1200px; height: 100vh; overflow: hidden;">
          <!-- Left Sidebar -->
          <div :class="isDark ? 'bg-grey-9' : 'bg-grey-2'" style="width: 280px; min-height: 100vh;">
            <LeftDrawer
              :is-dark="isDark"
              @toggle-theme="toggleTheme"
            />
          </div>
          
          <!-- Main Content Area - Desktop -->
          <div :class="isDark ? 'bg-grey-10' : 'bg-grey-1'" class="col" style="height: 100vh; overflow-y: auto;">
            <div class="q-pa-md" style="max-width: 600px; margin: 0 auto;">
              <NuxtLoadingIndicator />
              <slot />
            </div>
          </div>

          <!-- Right Sidebar Component -->
          <RightDrawer :is-dark="isDark" />
        </div>

        <!-- Mobile Content Area - Full Width -->
        <div v-else :class="isDark ? 'bg-grey-10' : 'bg-grey-1'" class="full-width" style="min-height: 100vh;">
          <div class="q-pa-md">
            <NuxtLoadingIndicator />
            <slot />
          </div>
        </div>
      </q-page>
      <!-- popup open at click of sign up -->
       <q-dialog v-model="mainStore.openSignupPopup">
        <div style="width: 500px; max-width: 90vw">
          <Register />
        </div>
      </q-dialog>

      <!-- Login Popup Modal -->
        <q-dialog v-model="mainStore.openLoginPopup">
          <div style="width: 500px; max-width: 90vw;">
            <Login />
          </div>
        </q-dialog>

        <!-- stepper modal -->
         <q-dialog v-model="mainStore.openSteperPopup">
          <div style="width: 500px; max-width: 90vw;">
            <StepperPopup />
          </div>
        </q-dialog>
    </q-page-container>
  </q-layout>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useQuasar } from 'quasar';
import LeftDrawer from '~/components/LeftDrawer.vue';
import RightDrawer from '~/components/RightDrawer.vue';
import { useMainStore } from '../store/main';
import Register from '~/components/authentication/Register.vue';
import Login from '~/components/authentication/Login.vue';
import StepperPopup from '~/components/StepperPopup.vue';

const $q = useQuasar();

const mainStore = useMainStore();

// Mobile drawer state
const leftDrawerOpen = ref(false);

const toggleTheme = () => {
  $q.dark.set(!$q.dark.isActive);
  localStorage.setItem('dark-mode', $q.dark.isActive ? 'true' : 'false');
};

const isDark = computed(() => $q.dark.isActive);
</script>