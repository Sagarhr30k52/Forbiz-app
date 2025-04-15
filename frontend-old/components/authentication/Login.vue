<template>
  <div class="row q-my-md">
    <div class="col-12 col-md-6 flex flex-center">
      <q-card flat class="" style="max-width: 500px">
        <q-card-section class="text-center">
          <img src="/assets/images/logo.jpeg" alt="Logo" class="logo-img" />
          <h2 class="welcome-text">Continue to your account</h2>
          <!-- <p class="sub-text">
            Get better deals, save your details for easy booking, and see all
            your trips in one place.
          </p> -->
        </q-card-section>

        <q-card-section class="q-pt-none">
          <q-form @submit.prevent="handleLogin" ref="loginForm">
            <q-input
              outlined
              label="Username"
              v-model="username"
              class="q-mb-md input-field"
              filled
              :rules="[(val) => !!val || 'Username is required']"
              lazy-rules
            />

            <q-input
              outlined
              label="Password"
              type="password"
              v-model="password"
              class="q-mb-md input-field"
              filled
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
              class="submit-btn full-width"
              :loading="loading"
            />
          </q-form>

          <div class="separator">Or sign up for an account</div>
          <q-btn
            label="Sign Up"
            outline
            rounded
            class="full-width signup-btn"
            @click="navigateTo('/signup')"
          />
        </q-card-section>
      </q-card>
    </div>

    <div class="col-12 col-md-6 flex flex-center">
      <q-card flat>
        <img :src="imageAsset" />
        <!-- <div class="absolute-bottom">
            <div class="text-h6">
              Welcome back! Sign in to access your dashboard.
            </div>
            <div class="text-subtitle2">
              Don't have an account? Sign up now and get started in minutes.
            </div>
          </div> -->
        <!-- </q-img> -->
      </q-card>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useQuasar } from "quasar";
import imageAsset from "/assets/images/signin.jpg";

const $q = useQuasar();
const username = ref("");
const password = ref("");
const loading = ref(false);
const loginForm = ref(null);

const handleLogin = async () => {
  const isValid = await loginForm.value.validate();
  if (!isValid) return;
  loading.value = true;
  try {
    await navigateTo("/");
    $q.notify({ type: "positive", message: "Login successful" });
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
.logo-img {
  max-width: 100px;
  margin-bottom: 1rem;
}

.welcome-text {
  font-size: 1.8rem;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.sub-text {
  font-size: 1rem;
  color: #666;
  margin-bottom: 1.5rem;
}

.separator {
  margin: 1rem 0;
  text-align: center;
  font-size: 1rem;
  color: #666;
}

.signup-btn {
  margin-top: 1rem;
  border: 1px solid black;
  color: black;
  font-weight: bold;
}

.submit-btn {
  background-color: black;
  color: white;
  border-radius: 8px;
  font-weight: 600;
  padding: 0.75rem;
}
</style>
