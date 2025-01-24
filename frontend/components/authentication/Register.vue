<template>
  <div class="q-pa-lg" style="padding: 2% 5%">
    <q-card bordered class="my-card">
      <q-card-section>
        <div>
          <img
            src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
            alt="Sign Up Image"
          />
        </div>
        <p style="font-size: 2rem; font-weight: 800" class="text-white">
          Sign Up to XYZ App
        </p>
      </q-card-section>
      <q-card-section class="q-pt-none">
        <q-form @submit.prevent="handleSubmit">
          <q-input
            outlined
            label="Email"
            v-model="form.email"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-input
            outlined
            label="First Name"
            v-model="form.first_name"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-input
            outlined
            label="Last Name"
            v-model="form.last_name"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-input
            outlined
            label="Mobile Number"
            v-model="form.mobile_number"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-input
            outlined
            label="Password"
            type="password"
            v-model="form.password"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-input
            outlined
            label="Confirm Password"
            type="password"
            v-model="form.password2"
            class="custom-input"
            input-style="color: gray; font-size: 1.5rem; font-weight: 400;"
            filled
            dark
          />
          <q-btn type="submit" label="Sign Up" class="submit-btn" />
        </q-form>
      </q-card-section>
    </q-card>
  </div>
</template>

<script>
import { ref } from "vue";
import { useQuasar } from "quasar";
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
        avatar: "https://cdn.quasar.dev/img/boy-avatar.png",
        actions: [
          {
            label: "Dismiss",
            color: "white",
            handler: () => {
              /* ... */
            },
          },
        ],
      });
    };
    const handleSubmit = async () => {
      try {
        const response = await registrationStore.submitRegistrationForm(
          form.value
        );
        console.log("Registration successful:", response);
        navigateTo("/login");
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
  width: 95%;
  max-width: 90%;
  background: black;
  padding: 4% 6%;
  border-radius: 20px;
}

.custom-input {
  margin-top: 2%;
  background: transparent;
  border: none;
  font-size: 1rem;
  font-weight: 200;
  color: gray;
}
.text-white {
  color: white;
}
.submit-btn {
  background-color: #f2f3f5;
  color: black;
  width: 100%;
  border-radius: 50px;
  font-size: 1.2rem;
  font-weight: 600;
  padding: 1% 0;
  margin-top: 3%;
}
.submit-btn:hover {
  background-color: #d4d4d8;
}
</style>
