<template>
  <q-card
    bordered
    flat
    class="q-my-md rounded-borders"
    :class="isDark ? 'bg-grey-9 text-white' : 'bg-white text-black'"
    
  >
    <q-card-section class="text-center" style="padding-top: 3rem;">
      <div :class="isDark ? 'text-h6 text-white' : 'text-h6 text-grey-9'">
        Sign Up to Forbiz
      </div>
    </q-card-section>

    <q-card-section class="q-pt-none q-pb-xl">
      <div class="column items-center">
        <q-form 
          @submit.prevent="handleSubmit" 
          ref="formRef"
          style="width: 300px; max-width: 100%"
        >
          <!-- Corrected q-input syntax - single tag with proper closing -->
          <q-input
            v-for="field in formFields"
            :key="field.label"
            v-model="form[field.model]"
            :label="field.label"
            :type="field.type || 'text'"
            :rules="field.rules"
            outlined
            dense
            :dark="isDark"
            class=""
            lazy-rules
          />

          <div class="flex justify-center">
            <q-btn
              outline
              rounded
              type="submit"
              label="Sign up"
              class=""
            />
          </div>
        </q-form>

        <div class="text-center q-mt-md">
          Already have an account?
          <a href="#" @click.prevent="showLogin" class="q-mt-md">Login</a>
        </div>
      </div>
    </q-card-section>
  </q-card>
</template>

<script setup>
import { useQuasar } from "quasar";
import { ref, computed } from "vue";
import { useMainStore } from "../../store/main";

// Theme handling
const $q = useQuasar();
const mainStore = useMainStore();

const isDark = computed(() => $q.dark.isActive);
const toggleTheme = () => {
  $q.dark.set(!$q.dark.isActive);
  localStorage.setItem("dark-mode", $q.dark.isActive ? "true" : "false");
};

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
    rules: [
      (val) => !!val || "Username is required",
      (val) => val.length >= 4 || "Username must be at least 4 characters",
    ],
  },
  {
    label: "Email",
    model: "email",
    rules: [
      (val) => !!val || "Email is required",
      (val) =>
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val) || "Please enter a valid email",
    ],
  },
  {
    label: "First Name",
    model: "first_name",
    rules: [
      (val) => !!val || "First name is required",
      (val) => val.length >= 2 || "First name must be at least 2 characters",
    ],
  },
  {
    label: "Last Name",
    model: "last_name",
    rules: [
      (val) => !!val || "Last name is required",
      (val) => val.length >= 2 || "Last name must be at least 2 characters",
    ],
  },
  {
    label: "Mobile Number",
    model: "mobile_number",
    rules: [
      (val) => !!val || "Mobile number is required",
      (val) =>
        /^\d{10}$/.test(val) || "Please enter a valid 10-digit mobile number",
    ],
  },
  {
    label: "Password",
    model: "password",
    type: "password",
    rules: [
      (val) => !!val || "Password is required",
      (val) => val.length >= 8 || "Password must be at least 8 characters",
      (val) =>
        /[A-Z]/.test(val) ||
        "Password must contain at least one uppercase letter",
      (val) =>
        /[a-z]/.test(val) ||
        "Password must contain at least one lowercase letter",
      (val) => /[0-9]/.test(val) || "Password must contain at least one number",
      (val) =>
        /[!@#$%^&*]/.test(val) ||
        "Password must contain at least one special character",
    ],
  },
  {
    label: "Confirm Password",
    model: "password2",
    type: "password",
    rules: [
      (val) => !!val || "Please confirm your password",
      (val) => val === form.value.password || "Passwords do not match",
    ],
  },
];

const formRef = ref(null);

const showLogin = () => {
  mainStore.toggleSignupPopup();
  mainStore.toggleLoginPopup();
};

const showNotify = (message, color) => {
  $q.notify({
    message,
    color,
    avatar: "https://cdn.quasar.dev/img/boy-avatar.png",
    actions: [{ label: "Dismiss", color: "white" }],
  });
};

const handleSubmit = async () => {
  try {
    const isValid = await formRef.value.validate();

    if (!isValid) {
      showNotify("Please fix the form errors", "warning");
      return;
    }

    const response = await useRegisterUser(form.value);
    console.log("Registration successful:", response);
    showNotify("Registration Successful", "positive");
    navigateTo("/login");
  } catch (error) {
    showNotify(error.message || "Registration failed", "negative");
    console.error("Registration failed:", error);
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