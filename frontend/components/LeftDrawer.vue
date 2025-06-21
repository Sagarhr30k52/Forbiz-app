<template>
  <!-- Mobile Drawer -->
  <q-drawer
    v-if="$q.screen.lt.md"
    :model-value="modelValue"
    @update:model-value="val => emit('update:modelValue', val)"
    :class="isDark ? 'bg-grey-9' : 'bg-grey-2'"
    overlay
    behavior="mobile"
    side="left"
    width="280"
  >
    <div class="q-pa-md">
      <!-- Logo/Brand -->
      <div class="text-center q-mb-xl">
        <h4 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none" style="font-weight: bold; letter-spacing: 2px;">
          tumblr
        </h4>
      </div>

      <!-- Navigation Menu -->
      <div class="q-gutter-sm">
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="explore" class="q-mr-md" size="20px" />
          Explore
        </q-btn>
        
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="groups" class="q-mr-md" size="20px" />
          Communities
        </q-btn>
        
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="palette" class="q-mr-md" size="20px" />
          Change palette
        </q-btn>

        <!-- Theme Toggle -->
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
          @click="toggleTheme"
        >
          <q-icon :name="isDark ? 'light_mode' : 'dark_mode'" class="q-mr-md" size="20px" />
          {{ isDark ? 'Light' : 'Dark' }} Mode
        </q-btn>
      </div>

      <!-- Sign up / Log in buttons -->
      <div class="q-mt-xl q-gutter-sm">
        <q-btn
          color="light-blue-6"
          label="Sign up"
          no-caps
          rounded
          class="full-width q-py-sm"
          style="font-weight: 500;"
          @click="mainStore.toggleSignupPopup"
        />
        <q-btn
          flat
          label="Log in"
          no-caps
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-sm"
          style="font-weight: 500;"
          @click="mainStore.toggleLoginPopup"
        />
      </div>
    </div>
  </q-drawer>

  <!-- Desktop Left Sidebar -->
  <div v-if="$q.screen.gt.sm" :class="isDark ? 'bg-grey-9' : 'bg-grey-2'" style="width: 280px; min-height: 100vh;">
    <div class="q-pa-md">
      <!-- Logo/Brand -->
      <div class="text-center q-mb-xl">
        <h4 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none" style="font-weight: bold; letter-spacing: 2px;">
          NZ
        </h4>
      </div>

      <!-- Navigation Menu -->
      <div class="q-gutter-sm">
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="explore" class="q-mr-md" size="20px" />
          Explore
        </q-btn>
        
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="groups" class="q-mr-md" size="20px" />
          Communities
        </q-btn>
        
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
        >
          <q-icon name="palette" class="q-mr-md" size="20px" />
          Change palette
        </q-btn>

        <!-- Theme Toggle -->
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start;"
          @click="toggleTheme"
        >
          <q-icon :name="isDark ? 'light_mode' : 'dark_mode'" class="q-mr-md" size="20px" />
          {{ isDark ? 'Light' : 'Dark' }} Mode
        </q-btn>
      </div>

      <!-- Sign up / Log in buttons -->
      <div class="q-mt-xl q-gutter-sm">
        <q-btn
          color="light-blue-6"
          label="Sign up"
          no-caps
          rounded
          class="full-width q-py-sm"
          style="font-weight: 500;"
          @click="mainStore.toggleSignupPopup"
        />
        <q-btn
          flat
          label="Log in"
          no-caps
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-sm"
          style="font-weight: 500;"
          @click="mainStore.toggleLoginPopup"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { useQuasar } from 'quasar';
import { useMainStore } from '@/store/main';

const $q = useQuasar();
const mainStore = useMainStore();

const props = defineProps({
  modelValue: {
    type: Boolean,
    required: true
  },
  isDark: {
    type: Boolean,
    required: true
  }
});

const emit = defineEmits(['update:modelValue', 'toggleTheme']);

const toggleTheme = () => {
  emit('toggleTheme');
};
</script>