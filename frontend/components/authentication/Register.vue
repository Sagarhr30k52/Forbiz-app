<template>
  <q-card bordered flat class="q-my-md" dark style="border-radius: 16px">
    <q-card-section>
      <div>
        <img
          src="/assets/images/logo.jpeg"
          alt="Logo"
          class="q-mx-auto"
          style="max-width: 100%; max-height: 10vw; object-fit: contain"
        />
      </div>
      <h4>Sign Up to Forbiz</h4>
    </q-card-section>
    <q-card-section class="q-pt-none q-pb-xl">
      <q-form @submit.prevent="handleSubmit">
        <q-input
          outlined
          label="Email"
          v-model="form.email"
          class="q-mb-md"
          filled
          dark
        />
        <q-input
          outlined
          label="First Name"
          v-model="form.first_name"
          class="q-mb-md"
          filled
          dark
        />
        <q-input
          outlined
          label="Last Name"
          v-model="form.last_name"
          class="q-mb-md"
          filled
          dark
        />
        <q-input
          outlined
          label="Mobile Number"
          v-model="form.mobile_number"
          class="q-mb-md"
          filled
          dark
        />
        <q-input
          outlined
          label="Password"
          type="password"
          v-model="form.password"
          class="q-mb-md"
          filled
          dark
        />
        <q-input
          outlined
          label="Confirm Password"
          type="password"
          v-model="form.password2"
          class="q-mb-xl"
          filled
          dark
        />
        <q-btn type="submit" label="Sign Up" class="submit-btn" />
      </q-form>
    </q-card-section>
  </q-card>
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
.submit-btn {
  background-color: var(--text-White);
  color: var(--text-Black);
  /* width: 100%; */
  border-radius: 50px;
  font-weight: 600;
}
</style>
