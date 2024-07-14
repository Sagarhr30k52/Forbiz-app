<template>
  <div>
    <q-toolbar class="bg-black text-white q-layout row justify-between">
      <div class="row">
        <div class="lt-md" style="position: relative; z-index: 1">
          <q-btn
            @click="toggleDrawer"
            class="q-mr-sm"
            flat
            round
            dense
            icon="menu"
          />
          <q-drawer
            show-if-above
            :width="200"
            v-model="drawer"
            :breakpoint="10000"
            elevated
            mini
            class="bg-primary text-white"
          >
            <q-list>
              <q-item
                v-for="option in options"
                :key="option.value"
                clickable
                v-ripple
              >
                <q-item-section>{{ option.label }}</q-item-section>
              </q-item>
            </q-list>
          </q-drawer>
        </div>
        <div><q-btn flat round dense icon="assignment_ind" /></div>
      </div>
      <div class="gt-sm">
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
      </div>
      <q-container>
        <q-icon name="account_circle" class="q-mr-md" />
        <q-btn color="teal">
          <div style="font-weight: 600; padding: 4px">Get started</div>
        </q-btn>
      </q-container>
    </q-toolbar>
    <!-- <div class="lt-md sidebar" :class="{ 'sidebar-open': sidebarOpen }">
      <q-list>
        <q-item v-for="(nav, index) in navLinks" :key="index" clickable @click="navigate(nav.link)">
          <q-item-section>
            <q-item-label>{{ nav.label }}</q-item-label>
          </q-item-section>
        </q-item>
      </q-list>
    </div> -->
  </div>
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

let sidebarOpen = ref(false);

const drawer = ref(false);
function toggleSidebar() {
  sidebarOpen.value = !sidebarOpen.value;
}

const toggleDrawer = () => {
  drawer.value = !drawer.value;
};
</script>

<style scoped>
.full-background {
  height: 100vh;
  background-position: center;
  background-size: cover;
  width: 100%;
}
.bg-gr {
  background-image: url("https://static.tradingview.com/static/bundles/alex-look-768.49e6f0bc631d271f0ec5.webp");
  height: "100vh";
  background-position: "center";
  background-size: "cover";
  width: "100%";
}
.sidebar {
  width: 200px;
  background-color: #fff;
  height: 100%;
  position: fixed;
  top: 0;
  left: 0;
  z-index: 1000;
  transform: translateX(-200px);
  transition: transform 0.3s ease;
}

.sidebar-open {
  transform: translateX(0);
}
</style>
