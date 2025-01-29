<template>
  <q-card bordered flat class="q-my-md" dark style="border-radius: 16px">
    <q-card-section>
      <img
        src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
        alt="Login mage"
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
        <!-- <div class="separator">
            <hr class="line" />
            <span class="text text-white">or use a social account</span>
            <hr class="line" />
          </div>

          <div class="row justify-evenly">
            <a href="#" class="custom-button">
              <img src="../../assets/search.png" alt="Google Icon" />
              <span class="text-black">Sign in with Google</span>
            </a>
            <a href="#" class="custom-button">
              <img src="../../assets/apple.png" alt="Apple Icon" />
              <span class="text-black">Sign in with Apple</span>
            </a>
          </div> -->
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
import { ref } from "vue";
import { useLandingApi } from "~/api/interceptor";
import { useQuasar } from "quasar";

const $q = useQuasar();
const { login } = useLandingApi();
const username = ref("");
const password = ref("");
const loading = ref(false);
const loginForm = ref(null);

// const isValidEmail = (val) => {
//   const emailPattern = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}$/;
//   return emailPattern.test(val);
// };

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
