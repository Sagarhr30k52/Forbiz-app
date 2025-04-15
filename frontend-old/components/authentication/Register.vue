<template>
  <div class="row q-my-lg">
    <div class="col-12 col-md-6 flex flex-center">
      <q-card flat class="" style="max-width: 500px">
        <q-card-section class="text-center">
          <img src="/assets/images/logo.jpeg" alt="Logo" class="logo-img" />
          <h2 class="welcome-text">Sign Up to Forbiz</h2>
        </q-card-section>

        <q-card-section class="q-pt-none">
          <q-form @submit.prevent="handleSubmit" ref="formRef">
            <q-input
              v-for="field in formFields"
              :key="field.label"
              v-model="form[field.model]"
              :label="field.label"
              :type="field.type || 'text'"
              :rules="field.rules"
              outlined
              filled
              class="q-mb-md"
              lazy-rules
            />

            <q-btn
              type="submit"
              label="Sign Up"
              class="submit-btn full-width"
            />
          </q-form>

          <div class="separator">Already have an account?</div>
          <q-btn
            label="Login"
            outline
            rounded
            class="full-width signup-btn"
            @click="navigateTo('/login')"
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

const form = ref({
  username: "",
  email: "",
  first_name: "",
  last_name: "",
  mobile_number: "",
  password: "",
  password2: "",
});

const formFields = [
  {
    label: "Username",
    model: "username",
    rules: [(val) => !!val || "Username is required"],
  },
  {
    label: "Email",
    model: "email",
    rules: [(val) => !!val || "Email is required"],
  },
  {
    label: "First Name",
    model: "first_name",
    rules: [(val) => !!val || "First name is required"],
  },
  {
    label: "Last Name",
    model: "last_name",
    rules: [(val) => !!val || "Last name is required"],
  },
  {
    label: "Mobile Number",
    model: "mobile_number",
    rules: [(val) => !!val || "Mobile number is required"],
  },
  {
    label: "Password",
    model: "password",
    type: "password",
    rules: [(val) => !!val || "Password is required"],
  },
  {
    label: "Confirm Password",
    model: "password2",
    type: "password",
    rules: [(val) => !!val || "Please confirm password"],
  },
];

const formRef = ref(null);

const handleSubmit = async () => {
  const isValid = await formRef.value.validate();
  if (!isValid) return;
  try {
    $q.notify({ type: "positive", message: "Signup successful" });
    navigateTo("/login");
  } catch (error) {
    $q.notify({ type: "negative", message: error.message || "Signup failed" });
  }
};
</script>

<style scoped>
.logo-img {
  max-width: 80px;
  margin-bottom: 0.5rem;
}

.welcome-text {
  font-size: 1.6rem;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.separator {
  margin: 0.5rem 0;
  text-align: center;
  font-size: 1rem;
  color: #666;
}

.signup-btn {
  margin-top: 0.5rem;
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
