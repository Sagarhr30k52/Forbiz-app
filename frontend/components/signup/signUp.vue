<template>
  <div class="q-pa-lg" style="padding: 33px 84px">
    <q-card dark bordered class="my-card">
      <q-card-section>
        <div>
          <img
            src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
            alt=""
          />
        </div>
        <p style="font-size: 28px; font-weight: 800">Sign Up to XYZ App</p>
      </q-card-section>
      <q-card-section class="q-pt-none">
        <div>
          <q-form @submit.prevent="handleSubmit">
            <q-input
              outlined
              label="Email"
              border-color="white"
              dark
              dense
              standout
              v-model="form.email"
              style="margin-top: 10px"
            />
            <q-input
              outlined
              label="First Name"
              border-color="white"
              dark
              dense
              standout
              v-model="form.first_name"
              style="margin-top: 10px"
            />
            <q-input
              outlined
              label="Last Name"
              border-color="white"
              dark
              dense
              standout
              v-model="form.last_name"
              style="margin-top: 10px"
            />
            <q-input
              outlined
              label="Mobile Number"
              border-color="white"
              dark
              dense
              standout
              v-model="form.mobile_number"
              style="margin-top: 10px"
            />
            <q-input
              outlined
              label="Password"
              border-color="white"
              dark
              dense
              standout
              v-model="form.password"
              style="margin-top: 10px"
            />
            <q-input
              outlined
              label="Confirm Password"
              border-color="white"
              dark
              dense
              standout
              v-model="form.password2"
              style="margin-top: 10px"
            />
            <q-btn
              type="submit"
              label="Sign Up"
              color="primary"
              style="margin-top: 10px"
            />
          </q-form>
        </div>
      </q-card-section>
    </q-card>
  </div>
</template>

<script>
import { ref } from "vue";
import { useRegistrationStore } from "~/store/registration";
import { useQuasar } from 'quasar'

export default {
  setup() {
    const form = ref({
      email: "",
      first_name: "",
      last_name: "",
      mobile_number: "",
      password: "",
      password2: "",
    });
    const $q = useQuasar();
    const showNotif = (message, color) => {
      $q.notify({
        message: message,
        color: color,
        avatar: 'https://cdn.quasar.dev/img/boy-avatar.png',
        actions: [
          { label: 'Dismiss', color: 'white', handler: () => { /* ... */ } }
        ]
      });
    };

    const registrationStore = useRegistrationStore();
    const handleSubmit = async () => {
      try {
        const response = await registrationStore.submitRegistrationForm(
          form.value
        );
        showNotif("Registration successful", "positive");
        console.log("Registration successful:", response);
        navigateTo('/login');
      } catch (error) {
        showNotif(error.message || "Registration failed", "negative");
        console.error("Registration failed:", error);
      }
    };

    return {
      form,
      handleSubmit,
    };
  },
};
</script>

<style scoped>
.my-card {
  width: "100%";
  max-width: 55rem;
  background: #323232;
}
.privacy {
  color: blue;
  text-decoration: underline;
}
.buttonContainer {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  margin: 10px;
  background-color: #d1caca;
}

.icon-text-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 20px;
  border: none;
  background-color: #cad4de;
  color: #333;
  font-family: Arial, sans-serif;
  font-weight: 800;
  font-size: 16px;
  cursor: pointer;
  outline: none;
  transition: background-color 0.3s ease;
  margin-top: 10px;
  border-radius: 3px;
}

.icon-text-button:hover {
  background-color: #a0aac2;
}

.button-icon {
  margin-right: 10px; /* Adjust space between icon and text */
}

.button-text {
  margin-left: 10px; /* Adjust space between icon and text */
}
</style>
