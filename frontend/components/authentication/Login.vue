<template>
  <div class="q-pa-lg q-px-lg row justify-center">
    <q-card bordered class="my-card">
      <q-card-section>
        <div class="q-mx-auto">
          <img
            src="/assets/images/logo.jpeg"
            alt="Logo"
            class="q-mx-auto"
            style="max-width: 100%; max-height: 10vw; object-fit: contain"
          />
        </div>
        <p class="text-white" style="font-size: 2vw; font-weight: 800">
          Continue to your account
        </p>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <p
          class="text-white"
          style="font-size: 1.5vw; font-weight: 400; line-height: 2vw"
        >
          Get better deals, save your details for easy booking, and see all your
          trips in one place.
        </p>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <div class="column justify-center">
          <p
            class="text-white"
            style="font-weight: 700; font-size: 20px; line-height: 2.5vw"
          >
            Continue with one of these:
          </p>

          <q-form @submit.prevent="handleLogin">
            <q-input
              outlined
              label="Enter Username"
              v-model="email"
              class="custom-input"
              input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
              filled
              dark
            />

            <q-input
              outlined
              label="Password"
              type="password"
              v-model="password"
              class="custom-input"
              input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
              filled
              dark
            />

            <q-btn
              type="submit"
              label="Login"
              color="black"
              flat
              class="login-btn"
            />
          </q-form>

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
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useLandingApi } from "~/api/interceptor";

const { login } = useLandingApi();
const email = ref("");
const password = ref("");

const handleLogin = async () => {
  try {
    const credentials = { email: email.value, password: password.value };
    const response = await login(credentials);
    navigateTo("/");
    console.log("Login successful:", response);
  } catch (error) {
    console.error("Login failed:", error);
  }
};
</script>

<style scoped>
.my-card {
  width: 95%;
  max-width: 700px;
  background: black;
  padding: 4% 6%;
  border-radius: 20px;
}

.login-btn {
  background-color: #f2f3f5;
  color: black;
  width: 100%;
  border-radius: 50px;
  font-size: 16px;
  font-weight: 600;
  padding: 1% 0;
  margin-top: 3%;
}

.text-white {
  color: white;
}

.privacy {
  color: blue;
  text-decoration: underline;
}

.custom-input .q-field__control {
  border-color: white;
  background: white;
  color: white;
}

.custom-input {
  margin-top: 2%;
  background: transparent;
  border: none;
  font-size: 1rem;
  font-weight: 200;
  color: gray;
}

.custom-button {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  font-weight: bold;
  padding: 1% 0;

  cursor: pointer;
  border: 1px solid #ccc;
  border-radius: 50px;
  transition: background-color 0.3s ease, color 0.3s ease;
  background-color: white;
  color: black;
  margin-top: 3%;
}

.custom-button:hover {
  background-color: #f0f0f0; /* Slight hover effect */
}

.custom-button img {
  height: 3vw;
  width: 3vw;
  margin-right: 5%;
}

.separator {
  display: flex;
  align-items: center;
  text-align: center;
  width: 100%;
  margin: 7% 0;
}

.line {
  flex-grow: 1;
  border: none;
  border-top: 1px solid #ccc;
  margin: 0 2%;
}

.text {
  white-space: nowrap;
  font-size: 1vw;
  color: white;
}
</style>
