<template>
  <q-container>
    <q-toolbar class="bg-black text-white q-layout row justify-between">
      <q-btn flat round dense icon="assignment_ind" />
      <q-container>
        <q-btn-dropdown stretch flat label="All Category">
          <q-list>
            <q-item
              v-for="(productDropDownItem, index) in productDropDownItems"
              :key="`x.${index}`"
              clickable
              v-close-popup
              tabindex="0"
            >
              <q-item-section>
                <q-item-label>{{
                  productDropDownItem?.description
                }}</q-item-label>
              </q-item-section>
            </q-item>
          </q-list>
        </q-btn-dropdown>
        <q-btn v-for="nav in navLinks" :key="nav.link">{{ nav.label }}</q-btn>
      </q-container>
      <q-container class="">
        <!-- <q-icon name="account_circle" class="q-mr-md" /> -->
        <q-icon name="account_circle" class="q-mr-md" />
        <q-btn
          color="grey-4 q-mr-md"
          text-color="purple"
          glossy
          unelevated
          label="Get started"
        />
      </q-container>
    </q-toolbar>
  </q-container>
</template>

<script setup>
const productDropDownItems = ref([
  { name: "1", description: "Shop By Category" },
  { name: "2", description: "Animal & pet supplies" },
  { name: "3", description: "Baby & Child" },
  { name: "4", description: "Beauty" },
  { name: "5", description: "Conscious brands" },
  { name: "6", description: "Electronics" },
  { name: "7", description: "Fashion and apparel" },
  { name: "8", description: "Home" },
  { name: "9", description: "Sports and outdoor" },
  { name: "10", description: "Luxuary" },
]);

const navLinks = [
  {
    link: "#most-popular",
    label: "Most Popular",
    icon: "",
  },
  {
    link: "#services",
    label: "Services",
    icon: "",
  },
  {
    link: "#partner",
    label: "Be Partner",
    icon: "",
  },
];
</script>

<style scoped>
.full-background {
  height: 100vh; /* Set the height to 100% of the viewport height */
  background-position: center; /* Center the background image */
  background-size: cover; /* Cover the entire container with the background image */
  width: 100%; /* Ensure the div spans the entire width of its container */
}
.bg-gr {
  background-image: url("https://static.tradingview.com/static/bundles/alex-look-768.49e6f0bc631d271f0ec5.webp");
  height: "100vh";
  background-position: "center";
  background-size: "cover";
  width: "100%";
}
</style>
