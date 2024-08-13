<template>
  <div class="q-pa-lg" style="padding: 33px 84px">
    <q-card bordered class="my-card">
      <q-card-section>
        <div>
          <img
            src="https://images.kiwi.com/illustrations/0x90/Login-Q85.png"
            alt="Sign Up Image"
          />
        </div>
        <p style="font-size: 28px; font-weight: 800" class="text-black">Sign Up to XYZ App</p>
      </q-card-section>
      <q-card-section class="q-pt-none">
        <q-form @submit.prevent="handleSubmit">
          <q-input
            outlined
            label="Email"
            v-model="form.email"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-input
            outlined
            label="First Name"
            v-model="form.first_name"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-input
            outlined
            label="Last Name"
            v-model="form.last_name"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-input
            outlined
            label="Mobile Number"
            v-model="form.mobile_number"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-input
            outlined
            label="Password"
            type="password"
            v-model="form.password"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-input
            outlined
            label="Confirm Password"
            type="password"
            v-model="form.password2"
            style="margin-top: 10px"
            :input-style="{ color: 'black' }"
            :label-style="{ color: 'gray' }"
          />
          <q-btn
            type="submit"
            label="Sign Up"
            color="primary"
            style="margin-top: 10px; width: 100%;"
          />
        </q-form>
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
  width: 100%;
  max-width: 55rem;
  background: white;
  padding: 2rem;
}
.text-black {
  color: black;
}
</style>
