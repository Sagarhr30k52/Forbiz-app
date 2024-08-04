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
            v-model="drawer"
            :breakpoint="10000"
            elevated
            overlay
            mini
            class="text-white bg-dark"
          >
            <div class="flex items-center justify-end q-pa-sm">
              <q-btn
                @click="toggleDrawer"
                class="q-mr-sm"
                flat
                round
                dense
                outline
                icon="close"
                size="md"
              />
            </div>
            <div class="flex flex-center column">
              <q-btn-dropdown
                stretch
                flat
                label="All Category"
                class="flex text-bold"
                style="font-size: 20px"
              >
                <q-list>
                  <q-item
                    v-for="(productDropDownItem, index) in productDropDownItems"
                    :key="`x.${index}`"
                    clickable
                    v-close-popup
                    tabindex="0"
                  >
                    <q-item-section>
                      <q-item-label
                        style="font-weight: bold; font-size: 18px"
                        >{{ productDropDownItem?.name }}</q-item-label
                      >
                    </q-item-section>
                  </q-item>
                </q-list>
              </q-btn-dropdown>

              <q-btn
                v-for="option in navLinks"
                :key="option.value"
                flat
                stretch
                :label="option.label"
                class="text-bold"
                style="font-size: 20px"
              />
            </div>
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
                  productDropDownItem.name
                }}</q-item-label>
              </q-item-section>
            </q-item>
          </q-list>
        </q-btn-dropdown>
        <q-btn v-for="nav in navLinks" :key="nav.link">{{ nav.label }}</q-btn>
      </div>
      <div class="search-container">
        <q-input  dark dense standout bg-color="white" color="black"label="search here"rounded v-model="text" input-class="text-right" class="q-ml-md text-black">
          <template v-slot:append>
            <q-icon name="search" style="color: black;"/>
            <!-- <q-icon v-else name="clear" class="cursor-pointer" style="color: black;" @click="text = ''" /> -->
          </template>
        </q-input>
        <q-btn color="teal" class="get-started-button">
          <div style="font-weight: 600; padding: 4px">Get started</div>
        </q-btn>
        
      </div>
    </q-toolbar>
  </div>
</template>

<script setup>
import {constants} from "../../constants/AppConstants"
const productDropDownItems=ref([])
const searchQuery = ref("");
 const {data:productDropDown,pending,error,refresh}=await useFetch(`${constants.navService.navDropDown}/?is_active=true`,{
      method: "GET",
      headers: { "Content-Type": "application/json" },
    })
    if (productDropDown.value) {
  productDropDownItems.value = productDropDown.value.map((item) => ({
    name: item.name,
  }));
}


// const productDropDownItems = ref([
//   { name: "1", description: "Shop By Category" },
//   { name: "2", description: "Animal & pet supplies" },
//   { name: "3", description: "Baby & Child" },
//   { name: "4", description: "Beauty" },
//   { name: "5", description: "Conscious brands" },
//   { name: "6", description: "Electronics" },
//   { name: "7", description: "Fashion and apparel" },
//   { name: "8", description: "Home" },
//   { name: "9", description: "Sports and outdoor" },
//   { name: "10", description: "Luxuary" },
// ]);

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

.q-card-section {
  display: flex;
  align-items: center;
  justify-content: center;
}
.search-container {
  display: flex;
  align-items: center;
}

.search-box {
  max-width: 300px;
  margin-right: 10px;
}

.search-button {
  color: rgb(29, 26, 26);
}

.get-started-button {
  background-color: teal;
  color: white;
  margin-left: 10px;
}
</style>
