<template>
  <div style="background: black; color: white">
    <!-- <q-layout
      view="lHh lpr lFf"
      container
      style="height: 400px;background-color: black;"
      class="shadow-2 rounded-borders"
    > -->
    <q-footer
      style="
        height: 400px;
        background-color: black;
        color: white;
        display: flex;
        justify-content: space-around;
        padding: 10px 10px;
      "
    >
      <div class="col" cols="3" style="color: black">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Products</q-item-label
        >
        <div class="row">
          <div class="col" v-for="(icon, index) in icons" :key="index" cols="4">
            <img
              class="bg-white rounded-borders q-mr-md"
              :src="icon.path"
              alt="Icon"
              style="width: 30px; height: 30px"
            />
          </div>
        </div>
      </div>

      <div class="col" cols="3">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Products</q-item-label
        >
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">FAQ</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shipping</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Returns</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Order Status</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white text-white"
                >Payment Options</q-item-label
              >
            </q-item-section>
          </q-item>
        </q-list>
      </div>

      <div class="col" cols="3">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Company</q-item-label
        >
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>

      <div class="col" cols="3">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Community
        </q-item-label>
        <!-- <q-item>
          <q-item-section>
            <q-icon name="fab fa-facebook-f" class="text-white q-mr-md" />
            <q-icon name="fab fa-twitter" class="text-white q-mr-md" />
            <q-icon name="fab fa-instagram" class="text-white q-mr-md" />
            <q-icon name="fab fa-linkedin-in" class="text-white q-mr-md" />
          </q-item-section>
        </q-item> -->
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>
      <div class="col" cols="3">
        <q-item-label class="text-white text-subtitle1 font-weight-bold" header
          >For business</q-item-label
        >
        <!-- <q-item>
          <q-item-section>
            <q-icon name="fab fa-facebook-f" class="text-white q-mr-md" />
            <q-icon name="fab fa-twitter" class="text-white q-mr-md" />
            <q-icon name="fab fa-instagram" class="text-white q-mr-md" />
            <q-icon name="fab fa-linkedin-in" class="text-white q-mr-md" />
          </q-item-section>
        </q-item> -->
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>
    </q-footer>
    <!-- </q-layout> -->
  </div>
</template>

<script setup>
import business from "/assets/images/business.png";
import social from "/assets/images/social-media.png";
import Xicon from "/assets/images/x.png";
import youtube from "/assets/images/youtube.png";
const icons = [
  {
    id: 1,
    path: business,
  },
  {
    id: 2,
    path: social,
  },
  {
    id: 3,
    path: Xicon,
  },
  {
    id: 4,
    path: youtube,
  },
];
</script>

<style scoped>
.bg-dark {
  background-color: #24262b;
}
.text-white {
  color: #ffffff;
}
</style>
