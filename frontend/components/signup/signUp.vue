<template>
  <div class="q-pa-lg" style="padding: 33px 84px;">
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
            <q-input label-color="white" standout="bg-teal text-white" outlined v-model="form.username" label="Username" :error="errors.username" @blur="validateUsername" border-color="white" />

            <q-input
              outlined
              label-color="white"
              standout="bg-teal text-white"
              v-model="form.password"
              label="Password"
              type="password"
              :error="errors.password"
              @blur="validatePassword"
            />
            <q-input
              outlined
              label-color="white"
              standout="bg-teal text-white"
              v-model="form.dob"
              label="Date of Birth"
              type="date"
              :error="errors.dob"
              @blur="validateDob"
            />
            <q-input
              outlined
              label-color="white"
              standout="bg-teal text-white"
              v-model="form.phoneNumber"
              label="Phone Number"
              type="tel"
              :error="errors.phoneNumber"
              @blur="validatePhoneNumber"
              
            />
            <q-input
              outlined
              label-color="white"
              standout="bg-teal text-white"
              v-model="form.email"
              label="Email"
              type="email"
              :error="errors.email"
              @blur="validateEmail"
            />

            <q-btn type="submit" label="Sign Up" color="primary" />
          </q-form>
        </div>
      </q-card-section>
    </q-card>
  </div>
</template>

<script>
import { ref } from "vue";

export default {
  setup() {
    const form = ref({
      username: "",
      password: "",
      dob: "",
      phoneNumber: "",
      email: "",
    });

    const errors = ref({
      username: "",
      password: "",
      dob: "",
      phoneNumber: "",
      email: "",
    });

    const validateUsername = () => {
      if (!form.value.username) {
        errors.value.username = "Username is required";
      } else {
        errors.value.username = "";
      }
    };

    const validatePassword = () => {
      if (!form.value.password) {
        errors.value.password = "Password is required";
      } else {
        errors.value.password = "";
      }
    };

    const validateDob = () => {
      if (!form.value.dob) {
        errors.value.dob = "Date of Birth is required";
      } else {
        errors.value.dob = "";
      }
    };

    const validatePhoneNumber = () => {
      if (!form.value.phoneNumber) {
        errors.value.phoneNumber = "Phone Number is required";
      } else {
        errors.value.phoneNumber = "";
      }
    };

    const validateEmail = () => {
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!form.value.email) {
        errors.value.email = "Email is required";
      } else if (!emailRegex.test(form.value.email)) {
        errors.value.email = "Invalid email format";
      } else {
        errors.value.email = "";
      }
    };

    const handleSubmit = () => {
      validateUsername();
      validatePassword();
      validateDob();
      validatePhoneNumber();
      validateEmail();
      if (
        errors.value.username ||
        errors.value.password ||
        errors.value.dob ||
        errors.value.phoneNumber ||
        errors.value.email
      ) {
        console.log("Form has errors, please fix them.");
        return;
      }
      console.log("Form submitted with:", form.value);
    };

    return {
      form,
      errors,
      handleSubmit,
      validateUsername,
      validatePassword,
      validateDob,
      validatePhoneNumber,
      validateEmail,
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
