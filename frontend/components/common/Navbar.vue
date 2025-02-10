<template>
  <div>
    <q-toolbar class="bg-black text-white q-layout row justify-between">
      <div class="row">
        <!-- Logo -->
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

      <!-- Right-side Drawer (For Desktop & Mobile) -->
      <div class="search-container">
        <q-btn
          v-if="!isLoggedIn"
          rounded
          outline
          @click="authenticate"
          icon="person"
        />

        <q-btn
          class="btn btn-gradient btn-glow btn-shape"
          label="Get Started"
        />

        <q-btn
          v-if="isLoggedIn"
          rounded
          outline
          @click="logout"
          label="Logout"
          color="primary"
        />

        <q-btn
          @click="toggleRightDrawer"
          class="q-mr-sm"
          flat
          round
          dense
          icon="menu"
        />

        <q-drawer
          side="right"
          v-model="rightDrawer"
          :breakpoint="10000"
          elevated
          overlay
          class="text-white bg-dark"
        >
          <div class="flex items-center justify-end q-pa-sm">
            <q-btn
              @click="toggleRightDrawer"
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
            <p :style="{ fontSize: '20px' }">All Industries</p>
            <q-list>
              <q-item
                v-for="industry in productDropDownItems"
                :key="industry.id"
                clickable
                v-close-popup
                tabindex="0"
                @click="redirect(industry.id)"
              >
                <q-item-section>
                  <q-item-label style="font-size: 18px">
                    {{ industry.name }}
                  </q-item-label>
                </q-item-section>
              </q-item>
            </q-list>

            <br />

            <q-btn
              v-if="isLoggedIn"
              unelevated
              rounded
              color="primary"
              label="Add Category"
              icon="add"
              outline
              @click="showAddCategoryPopup = true"
            />
          </div>
        </q-drawer>
      </div>
    </q-toolbar>

    <q-dialog v-model="showAddCategoryPopup">
      <q-card style="width: 500px">
        <q-card-section>
          <div class="text-h6">Add New Category</div>
        </q-card-section>
        <q-card-section>
          <q-input v-model="newCategory" label="Category Name" filled />
        </q-card-section>
        <q-card-actions align="right" class="q-pb-md">
          <q-btn flat label="Cancel" v-close-popup />
          <q-btn
            outline
            rounded
            label="Create"
            color="positive"
            @click="addCategory"
          />
        </q-card-actions>
      </q-card>
    </q-dialog>
  </div>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";
import { useAccountStore } from "@/store/accounts";
import { ref, computed, onMounted } from "vue";

const appStore = useAppStore();
const accountStore = useAccountStore();

const drawer = ref(false);
const rightDrawer = ref(false);
const showAddCategoryPopup = ref(false);
const newCategory = ref("");

const isLoggedIn = computed(() => !!accountStore.accessToken);

onMounted(async () => {
  await appStore.getCategoriesFromAPI();
});

const productDropDownItems = computed(() => appStore.categories);

const redirect = (categoryId) => {
  navigateTo(`/category/${categoryId}`);
};

const toggleDrawer = () => {
  drawer.value = !drawer.value;
};

const toggleRightDrawer = () => {
  rightDrawer.value = !rightDrawer.value;
};

const authenticate = () => {
  navigateTo("/login");
};

const logout = () => {
  accountStore.clearTokens();
};

const addCategory = () => {
  if (newCategory.value.trim()) {
    appStore.addCategory(newCategory.value);
    newCategory.value = "";
    showAddCategoryPopup.value = false;
  }
};
</script>

<style scoped>
.search-container {
  display: flex;
  align-items: center;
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

.btn-glow:hover {
  box-shadow: rgba(var(--primary-color), 0.5) 0px 0px 20px 0px;
}
</style>
