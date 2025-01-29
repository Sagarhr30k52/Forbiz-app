<template>
  <q-card bordered flat class="q-my-md" dark style="border-radius: 16px">
    <q-card-section>
      <img
        src="/assets/images/logo.jpeg"
        alt="Logo"
        class="q-mx-auto"
        style="max-width: 100%; max-height: 100px; object-fit: contain"
      />
      <h4 class="q-mb-none">Continue to your account</h4>
    </q-card-section>

    <q-card-section class="q-pt-none">
      <p class="q-my-none">
        Get better deals, save your details for easy booking, and see all your
        trips in one place.
      </p>
    </q-card-section>

    <q-card-section class="q-pt-none q-pb-xl">
      <div class="column justify-center">
        <q-form @submit.prevent="handleLogin" ref="loginForm">
          <q-input
            outlined
            label="Username"
            v-model="username"
            class="q-mb-md"
            filled
            dark
            :rules="[(val) => !!val || 'Username is required']"
            lazy-rules
          />

          <q-input
            outlined
            label="Password"
            type="password"
            v-model="password"
            class="q-mb-md"
            filled
            dark
            :rules="[
              (val) => !!val || 'Password is required',
              (val) =>
                val.length >= 4 || 'Password must be at least 4 characters',
            ]"
            lazy-rules
          />

          <q-btn
            type="submit"
            label="Login"
            class="submit-btn"
            :loading="loading"
          />
        </q-form>

        <br />
        <br />
        <br />

        <div>
          Don't have an account?
          <br />
          <q-btn
            label="Sign Up"
            outline
            rounded
            class="q-mt-md"
            @click="navigateTo(`/signup`)"
          />
        </div>
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
import { ref } from "vue";
import { useQuasar } from "quasar";

const $q = useQuasar();
const username = ref("");
const password = ref("");
const loading = ref(false);
const loginForm = ref(null);

const handleLogin = async () => {
  const isValid = await loginForm.value.validate();

  if (!isValid) {
    return;
  }

  loading.value = true;

  try {
    const credentials = { username: username.value, password: password.value };
    const response = await login(credentials);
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
