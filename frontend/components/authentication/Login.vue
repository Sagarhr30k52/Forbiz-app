<template>
  <q-card
    bordered
    flat
    class="q-my-md rounded-borders"
    :class="isDark ? 'bg-grey-9 text-white' : 'bg-white text-black'"
    
  >
    <q-card-section class="flex flex-center" style="padding-top: 3rem;">
      <div class="text-h6 q-mb-none text-center" :class="isDark ? 'text-white' : 'text-grey-9'">
        Continue to your account
      </div>
    </q-card-section>

    <q-card-section class="q-pt-none">
      <p class="q-my-none text-center" :class="isDark ? 'text-grey-4' : 'text-grey-8'">
        Get better deals, save your details for easy booking, and see all your
        trips in one place.
      </p>
    </q-card-section>

    <q-card-section class="q-pt-none q-pb-xl">
      <div class="column items-center">
        <q-form @submit.prevent="handleLogin" ref="loginForm" style="width: 300px; max-width: 100%">
          <!-- First input field - properly closed -->
          <q-input
            outlined
            label="Username"
            v-model="username"
            class=""
            filled
            :dark="isDark"
            dense
            :rules="[(val) => !!val || 'Username is required']"
            lazy-rules
          />

          <!-- Second input field - fixed syntax -->
          <q-input
            outlined
            label="Password"
            type="password"
            v-model="password"
            class=""
            filled
            :dark="isDark"
            dense
            :rules="[
              (val) => !!val || 'Password is required',
              (val) =>
                val.length >= 4 || 'Password must be at least 4 characters',
            ]"
            lazy-rules
          />

          <div class="flex justify-center">
            <q-btn
              outline
              rounded
              type="submit"
              label="Login"
              class=""
              :loading="loading"
            />
          </div>
        </q-form>

        <div class="text-center q-mt-md">
          Don't have an account?
          <a href="#" @click.prevent="showSignup" class="q-mt-md">Sign Up</a>
        </div>
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
import { ref } from "vue";
import { useQuasar } from "quasar";
import { useMainStore } from "../../store/main";

const $q = useQuasar();
const mainStore = useMainStore();

// theme handle
const isDark = computed(() => $q.dark.isActive);
const toggleTheme = () => {
  $q.dark.set(!$q.dark.isActive);
  localStorage.setItem("dark-mode", $q.dark.isActive ? "true" : "false");
};

const username = ref("");
const password = ref("");
const loading = ref(false);
const loginForm = ref(null);

const showSignup = () => {
  mainStore.toggleLoginPopup();
  mainStore.toggleSignupPopup();
};

const handleLogin = async () => {
  const isValid = await loginForm.value.validate();

  if (!isValid) {
    return;
  }

  loading.value = true;

  try {
    const credentials = { username: username.value, password: password.value };
    const response = await login(credentials);
    mainStore.toggleLoginPopup();
    await navigateTo("/");
    $q.notify({
      type: "positive",
      message: "Login successful",
    });
  } catch (error) {
    $q.notify({
      type: "negative",
      message: error.message || "Login failed. Please try again.",
    });
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.submit-btn {
  background-color: var(--text-White);
  color: var(--text-Black);
  border-radius: 50px;
  font-weight: 600;
}
</style>