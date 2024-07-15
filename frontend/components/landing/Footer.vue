<template>
  <q-footer class="row flex flex-center text-white bg-dark q-pa-md">
    <div class="col-12 col-md-3 q-pl-md q-pl-none">
      <q-item-label class="text-white text-bold" header>Products</q-item-label>
      <div class="row">
        <div class="col-2" v-for="(icon, index) in icons" :key="index">
          <img
            class="bg-white rounded-borders q-mr-md"
            :src="icon.path"
            :alt="icon.alt"
            style="width: 30px; height: 30px"
          />
        </div>
      </div>
    </div>

    <div class="col-12 col-md-3 q-mt-lg q-mt-none">
      <q-item-label class="text-white text-bold" header>Products</q-item-label>
      <q-list dense>
        <q-item
          v-for="(product, i) in productLinks"
          :key="i"
          clickable
          @click="navigateTo(product.link)"
        >
          <q-item-section>
            <q-item-label class="text-white">{{ product.label }}</q-item-label>
          </q-item-section>
        </q-item>
      </q-list>
    </div>

    <div class="col-12 col-md-3">
      <q-item-label class="text-white text-bold" header>Company</q-item-label>
      <q-list dense>
        <q-item
          v-for="(company, i) in companyLinks"
          :key="i"
          clickable
          @click="navigateTo(company.link)"
        >
          <q-item-section>
            <q-item-label class="text-white">{{ company.label }}</q-item-label>
          </q-item-section>
        </q-item>
      </q-list>
    </div>

    <div class="col-12 col-md-3">
      <q-item-label class="text-white text-bold" header>Business</q-item-label>
      <q-list dense>
        <q-item
          v-for="(business, i) in businessLinks"
          :key="i"
          clickable
          @click="navigateTo(business.link)"
        >
          <q-item-section>
            <q-item-label class="text-white">{{ business.label }}</q-item-label>
          </q-item-section>
        </q-item>
      </q-list>
    </div>
  </q-footer>
</template>

<script setup>
import linkedin from "/assets/images/business.png";
import fb from "/assets/images/social-media.png";
import Xicon from "/assets/images/x.png";
import youtube from "/assets/images/youtube.png";
const icons = [
  {
    id: 1,
    path: linkedin,
    alt: "NZ linkedin",
  },
  {
    id: 2,
    path: fb,
    alt: "NZ Facebook",
  },
  {
    id: 3,
    path: Xicon,
    alt: "NZ x",
  },
  {
    id: 4,
    path: youtube,
    alt: "NZ youtube",
  },
];

const productLinks = [
  {
    label: "Shipping",
    link: "#",
  },
  {
    label: "Returns",
    link: "#",
  },
  {
    label: "Order Status",
    link: "#",
  },
  {
    label: "Payment Options",
    link: "#",
  },
];
const companyLinks = [
  {
    label: "Watch",
    link: "#",
  },
  {
    label: "Bag",
    link: "#",
  },
  {
    label: "Shoes",
    link: "#",
  },
  {
    label: "Dress",
    link: "#",
  },
];
const businessLinks = [
  {
    label: "Watch",
    link: "#",
  },
  {
    label: "Bag",
    link: "#",
  },
  {
    label: "Shoes",
    link: "#",
  },
  {
    label: "Dress",
    link: "#",
  },
];
</script>

<style scoped></style>
