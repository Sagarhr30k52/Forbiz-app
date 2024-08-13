<template>
  <div class="q-pa-lg q-px-lg row justify-center">
    <q-card bordered class="my-card">
      <q-card-section>
        <div>
          <img
            src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
            alt="Sign Up Image"
          />
        </div>
        <p class="text-black" style="font-size: 28px; font-weight: 800;">
          Continue to your account
        </p>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <p class="text-black" style="font-size: 1rem; font-weight: 400; line-height: 1.4rem;">
          Get better deals, save your details for easy booking, and see all your
          trips in one place.
        </p>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <div class="column justify-center">
          <p class="text-black" style="font-weight: 700; font-size: 20px; line-height: 24px;">
            Continue with one of these:
          </p>

          <q-form @submit.prevent="handleLogin">
            <q-input
              outlined
              label="Enter Mobile Number or Email"
              v-model="email"
              style="margin-top: 10px; background: white; border-color: black;"
              class="custom-input"
            />
            <q-input
              outlined
              label="Password"
              type="password"
              v-model="password"
              style="margin-top: 10px; background: white; border-color: black;"
              class="custom-input"
            />
            <q-btn
              type="submit"
              label="Login"
              color="primary"
              style="margin-top: 10px; width: 100%;"
            />
          </q-form>
          
          <div class="separator">
            <hr class="line" />
            <span class="text text-black">or use a social account</span>
            <hr class="line" />
          </div>

          <div class="row justify-evenly" style="margin-top: 20px;">
            <a href="#" class="custom-button">
              <img src="../../assets/search.png" alt="Google Icon" />
              <span class="text-black">Sign in with Google</span>
            </a>
            <a href="#" class="custom-button">
              <img src="../../assets/apple.png" alt="Apple Icon" />
              <span class="text-black">Sign in with Apple</span>
            </a>
          </div>
        </div>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <!-- <q-checkbox
          indeterminate-value="maybe"
          v-model="theModel2"
          label="Remember me"
          color="primary"
        /> -->
      </q-card-section>

      <!-- <q-card-section class="q-pt-none">
        <span class="text-black">
          By continuing you agree to our
          <a class="privacy">Terms of Service</a> and
          <a class="privacy">Privacy Policy</a>.
        </span>
      </q-card-section> -->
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
  width: 100%;
  max-width: 55rem;
  background: white;
  padding: 20px 30px;
}

.text-black {
  color: black;
}

.privacy {
  color: blue;
  text-decoration: underline;
}

.custom-input .q-field__control {
  border-color: black;
  background: white;
  color: black;
}

.custom-button {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  color: black;
  font-weight: bold;
  padding: 10px 20px;
  text-decoration: none;
  cursor: pointer;
  border: 1px solid rgb(148, 144, 144);
  border-radius: 10px;
  transition: background-color 0.3s ease;
  margin-top: 10px;
}

.custom-button img {
  height: 25px;
  width: 25px;
  margin-right: 10px;
}

.separator {
  display: flex;
  align-items: center;
  text-align: center;
  width: 100%;
  margin: 20px 0;
}

.line {
  flex-grow: 1;
  border: none;
  border-top: 1px solid #ccc;
  margin: 0 10px;
}

.text {
  white-space: nowrap;
  font-size: 14px;
  color: #666;
}
</style>
