<template>
  <!-- https://images.kiwi.com/illustrations/0x90/Login-Q85.png -->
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
            <q-input
              label-color="white"
              standout="bg-teal text-white"
              outlined
              label="Username"
              border-color="white"
              style="margin-top: 10px"
            />
            <!-- v-model="form.username"
              :error="errors.username"
              @blur="validateUsername" -->

            <q-input
              outlined
              label-color="white"
              standout="bg-teal text-white"
              label="Password"
              type="password"
              style="margin-top: 10px"
            />
            <!-- :error="errors.password"
              v-model="form.password"
              @blur="validatePassword" -->
            <q-btn
              style="margin-top: 10px"
              @click="login"
              label="Login"
              color="primary"
            />
          </div>
          <div class="row justify-evenly" style="margin-top: 20px;">
            <img src="../../assets/facebook.png" style="height: 50px;width: 50px; cursor: pointer;" alt="">
            <img src="../../assets/search.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
            <img src="../../assets/apple.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
            <img src="../../assets/reels.png" style="height: 50px;width: 50px;cursor: pointer;"  alt="">
          </div>

          <!-- <button class="icon-text-button">
            <span class="button-icon"> <q-icon name="account_circle" class="q-mr-md" /></span>
            <span class="button-text">Continue with Google</span>
          </button>
          <button class="icon-text-button">
            <span class="button-icon"> <q-icon name="account_circle" class="q-mr-md" /></span>
            <span class="button-text">Continue with Facebook</span>
          </button>
          <button class="icon-text-button">
            <span class="button-icon"> <q-icon name="account_circle" class="q-mr-md" /></span>
            <span class="button-text">Continue with Twitter</span>
          </button>
          <button class="icon-text-button">
            <span class="button-icon"> <q-icon name="account_circle" class="q-mr-md" /></span>
            <span class="button-text">Continue with Apple</span>
          </button> -->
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

<script></script>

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
