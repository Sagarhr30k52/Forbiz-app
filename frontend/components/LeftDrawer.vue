<template>
  <div class="q-pa-md">
    <!-- Logo/Brand -->
    <div class="text-center q-mb-xl">
      <h4
        :class="isDark ? 'text-white' : 'text-grey-8'"
        class="q-ma-none"
        style="font-weight: bold; letter-spacing: 2px"
      >
        Forbiz
      </h4>
    </div>

    <!-- Navigation Menu -->
    <div class="q-gutter-sm">
      <nuxt-link to="/">
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start"
        >
          <q-icon name="explore" class="q-mr-md" size="20px" />
          Explore
        </q-btn>
      </nuxt-link>

      <nuxt-link to="/industry">
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start"
        >
          <q-icon name="groups" class="q-mr-md" size="20px" />
          Industries
        </q-btn>
      </nuxt-link>

      <!-- Theme Toggle -->
      <nuxt-link to="">
        <q-btn
          flat
          no-caps
          align="left"
          :class="isDark ? 'text-grey-4' : 'text-grey-7'"
          class="full-width q-py-md"
          style="justify-content: flex-start"
          @click="toggleTheme"
        >
          <q-icon
            :name="isDark ? 'light_mode' : 'dark_mode'"
            class="q-mr-md"
            size="20px"
          />
          {{ isDark ? "Light" : "Dark" }} Mode
        </q-btn>
      </nuxt-link>
    </div>

    <!-- Sign up / Log in buttons -->
    <div v-if="!token" class="q-mt-xl q-gutter-sm">
      <q-btn
        color="light-blue-6"
        label="Sign up"
        no-caps
        rounded
        class="full-width q-py-sm"
        style="font-weight: 500"
        @click="mainStore.toggleSignupPopup"
      />
      <q-btn
        flat
        label="Log in"
        no-caps
        :class="isDark ? 'text-grey-4' : 'text-grey-7'"
        class="full-width q-py-sm"
        style="font-weight: 500"
        @click="mainStore.toggleLoginPopup"
      />
    </div>

    <!-- Logout button -->
    <div v-else class="q-mt-xl">
      <q-btn
        color="negative"
        label="Log out"
        no-caps
        rounded
        class="full-width q-py-sm"
        style="font-weight: 500"
        @click="handleLogout"
      />
    </div>

    <div class="">
      <q-btn
        flat
        label="Create Post"
        no-caps
        :class="isDark ? 'text-grey-4' : 'text-grey-7'"
        class="full-width q-py-sm"
        style="font-weight: 500"
        @click="mainStore.toggleSteperPopup()"
      />
    </div>
  </div>
</template>

<script setup>
import { useQuasar } from "quasar";
import { useMainStore } from "@/store/main";

const $q = useQuasar();
const mainStore = useMainStore();

const props = defineProps({
  isDark: {
    type: Boolean,
    required: true,
  },
});

const emit = defineEmits(["toggleTheme"]);

const toggleTheme = () => {
  emit("toggleTheme");
};

const token = ref(false);
onMounted(async () => {
  const localToken = localStorage.getItem("accessToken");
  if (localToken) {
    token.value = true;
  }
});
const loading = ref(false);
const handleLogout = async () => {
  loading.value = true;
  try {
    const response = await logout();
    await navigateTo("/");
    $q.notify({
      type: "positive",
      message: "Logout successful",
    });
  } catch (error) {
    $q.notify({
      type: "negative",
      message: error.message || "Logout failed. Please try again.",
    });
  } finally {
    loading.value = false;
  }
};
</script>
