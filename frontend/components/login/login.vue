<template>
  <div class="q-pa-lg q-px-lg row justify-center">
    <q-card dark bordered class="my-card">
      <q-card-section>
        <div>
          <img
            src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
            alt=""
          />
        </div>
        <p style="font-size: 28px; font-weight: 800">
          Continue to your account
        </p>
      </q-card-section>

      <q-card-section class="q-pt-none">
        <p style="font-size: 1rem; font-weight: 400; line-height: 1.4rem">
          Get better deals, save your details for easy booking, and see all your
          trips in one place.
        </p>
      </q-card-section>
      <q-card-section class="q-pt-none">
        <div class="column justify-center">
          <p style="font-weight: 700; font-size: 20px; line-height: 24px">
            Continue with one of these:
          </p>
          <div class="column">
            <q-form @submit.prevent="handleLogin">
              <!-- <Field name="email" :rules="validateEmail" v-slot="{ field, errors }"> -->
            <q-input
              outlined
              label="Enter Mobile Number or Email"
              border-color="white"
               dark dense standout 
              v-model="email"
              style="margin-top: 10px"
            />
            <!-- </Field> -->
            <q-input
              outlined
              label="Password"
              type="password"
               dark dense standout 
              v-model="password"
              style="margin-top: 10px"
            />
            <q-btn
              type="submit"
              label="Login"
              color="primary"
              style="margin-top: 10px"
            />
            </q-form>
          </div>
          <div class="row justify-evenly" style="margin-top: 20px;">
            <img src="../../assets/facebook.png" style="height: 50px;width: 50px; cursor: pointer;" alt="">
            <img src="../../assets/search.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
            <img src="../../assets/apple.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
            <img src="../../assets/reels.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
          </div>
        </div>
      </q-card-section>
      <q-card-section class="q-pt-none">
        <q-checkbox
          indeterminate-value="maybe"
          v-model="theModel2"
          label="Remember me"
        />
      </q-card-section>
      <q-card-section class="q-pt-none">
        <span
          >By continuing you agree to our
          <a class="privacy">Terms of Service</a> and
          <a class="privacy">Privacy Policy</a> Policy.</span
        >
      </q-card-section>
    </q-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useLandingApi } from '~/api/interceptor';
import { Form, Field } from 'vee-validate';

const { login } = useLandingApi();

const email = ref('');
const password = ref('');


const handleLogin = async () => {
  console.log("clicked")
  try {
    const credentials = { email: email.value, password: password.value };
    const response = await login(credentials);
    navigateTo('/');
    console.log('Login successful=====>', response);
  } catch (error) {
    console.error('Login failed=====>', error);
  }
};

onMounted(() => {
  console.log("apiUrl:")
})
</script>

<style scoped>
.my-card {
  width: "100%";
  max-width: 55rem;
  background: #323232;
  padding: 20px;
}
.privacy {
  color: blue;
  text-decoration: underline;
}

.icon-text-button:hover {
  background-color: #a0aac2;
}

.button-icon {
  margin-right: 10px;
}

.button-text {
  margin-left: 10px; 
}
</style>
