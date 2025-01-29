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
        <div>
          <q-btn flat @click="navigateTo('/')">
            <q-avatar size="100px" square>
              <img
                src="@/assets/images/logo.jpeg"
                style="object-fit: cover; background-blend-mode: screen"
              />
            </q-avatar>
          </q-btn>
        </div>
      </div>
      <div
        class="gt-sm"
        style="
          font-weight: 600;
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
            Helvetica, Arial, sans-serif;
          font-size: 16px;
        "
      >
        <q-btn-dropdown stretch flat label="All Industries">
          <q-list>
            <q-item
              v-for="productDropDownItem in productDropDownItems"
              :key="productDropDownItem.id"
              clickable
              v-close-popup
              tabindex="0"
              @click="redirect(productDropDownItem.id)"
            >
              <q-item-section>
                <q-item-label>{{ productDropDownItem.name }}</q-item-label>
              </q-item-section>
            </q-item>
          </q-list>
        </q-btn-dropdown>
        <!-- <q-btn v-for="nav in navLinks" :key="nav.link">{{ nav.label }}</q-btn> -->
      </div>
      <div class="search-container">
        <q-btn rounded outline @click="authenticate">
          <q-icon name="person" />
        </q-btn>
        <button class="btn btn-gradient btn-glow btn-shape">Get started</button>
        <!-- <q-toggle
          v-model="darkMode"
          label="Toggle Dark Mode"
          color="primary"
          @input="darkMode = !darkMode"
        /> -->
      </div>
    </q-toolbar>
  </div>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";

const appStore = useAppStore();
const darkMode = ref(false);

onMounted(async () => {
  await appStore.getCategoriesFromAPI();
});

const productDropDownItems = computed(() => appStore.categories);

const redirect = (categoryId) => {
  navigateTo(`/category/${categoryId}`);
};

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
  // {
  //   link: "#partner",
  //   label: "Be Partner",
  //   icon: "",
  // },
];

let sidebarOpen = ref(false);

const drawer = ref(false);

const toggleDrawer = () => {
  drawer.value = !drawer.value;
};

const authenticate = () => {
  navigateTo("/login");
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
.btn {
  font-family: "DM Sans", sans-serif;
  font-size: 18px;
  padding: 6px 20px;
  margin: 7px;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.3s ease;
  border-radius: 7px;
}

.btn:hover {
  transition: all 0.3s ease;
}

.btn-glow:hover {
  box-shadow: rgba(var(--primary-color), 0.5) 0px 0px 20px 0px;
}

/* .btn-shape::after{
bottom:0;
contain: strict;
content: "";
flex:0 0 auto;
left:0;
position:absolute;
right:1px;
top:0;
z-index: -1;
border-bottom-right-radius:10px ;
border-top-right-radius: 20px;
transform: translate(30px);
} */
</style>
