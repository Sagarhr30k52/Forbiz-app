<template>
  <div style="padding: 10px 50px; margin-top: 20px; margin-bottom: 30px">
    <div class="text-h4 text-weight-bolder">
      {{ storeTitle }}
    </div>
    <div class="text-h6 text-body2 q-my-sm">
      {{ storeSubTitle }}
    </div>
    <div class="col gt-sm">
      <div>
        <q-carousel
          v-model="slide"
          transition-prev="slide-right"
          transition-next="slide-left"
          swipeable
          animated
          control-color="primary"
          navigation
          padding
          arrows
          class="bg-grey-2"
          style="border-radius: 1.5rem;"
        >
          <q-carousel-slide
            v-for="row in featuredStore"
            :name="row.id"
            :key="row.id"
            class="column no-wrap"
          >
            <div
              class="row fit justify-between items-center q-gutter-md q-col-gutter no-wrap"
            >
              <q-card
                v-for="(product, i) in row.products"
                :key="i"
                class="col-md bg-grey-1"
                flat
                style="border-radius: 1.5rem"
              >
                <q-img
                  :src="product.image"
                  :alt="product.altText"
                  class="card-image"
                />
                <q-card-section>
                  <div class="text-h6">
                    {{ product.altText }}
                  </div></q-card-section
                >
              </q-card>
            </div>
          </q-carousel-slide>
        </q-carousel>
      </div>
    </div>
    <div class="col lt-md">
      <div>
        <q-carousel
          v-model="slide"
          transition-prev="slide-right"
          transition-next="slide-left"
          swipeable
          animated
          control-color="primary"
          arrows
          class="q-pa-none bg-gray-2"
          style="border-radius: 1.5rem; height: auto;"
        >
          <q-carousel-slide
            v-for="row in mobileFeaturedStore"
            :name="row.id"
            :key="row.id"
            class="flex-center"
          >
            <div class="text-center">
              <q-card flat class="bg-grey-1" style="border-radius: 1.5rem">
                <q-img :src="row.image" :alt="row.altText" class="card-image" />
                <q-card-section>
                  <div class="text-h5">
                    {{ row.altText }}
                  </div>
                </q-card-section>
              </q-card>
            </div>
          </q-carousel-slide>
        </q-carousel>
      </div>
    </div>
    <div class="text-body2 q-my-sm">
      {{ footerText }}
    </div>
  </div>
</template>

<script setup>
const featuredStore = ref([
  {
    id: 1,
    products: [
      {
        id: 1,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look fantastic",
        link: "",
      },
      {
        id: 2,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/1hJLupQVApPkZoJnxWqCxp/2d784954ad8429d8fbbf32b44713dcb3/Shop-Directory-640-x-480-2.jpg?w=1920&q=75",
        altText: "Look Good",
        link: "",
      },
      {
        id: 3,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/zTmWGkQTY7jRBWYwD6SeG/9fe7b34b3e67da6ccf38502a8432ed86/Calvin-Klein.jpg?w=1920&q=75",
        altText: "Look fantastical",
        link: "",
      },
    ],
  },
  {
    id: 2,
    products: [
      {
        id: 4,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look fantasts",
        link: "",
      },
      {
        id: 5,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look awesome",
        link: "",
      },
      {
        id: 6,
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "look beautiful",
        link: "",
      },
    ],
  },
]);
const mobileFeaturedStore = computed(() => {
  return featuredStore.value
    .map((row) => row.products)
    .flat(1)
    .slice(0, 5);
});

const slide = ref(1);

const storeTitle = "Featured Store";
const storeSubTitle =
  "Shop top global content creators' wardrobes and recommendations.";
const footerText = "Show more stores in Fashion & Apparel";
</script>

<style scoped>
.card-container {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
}

.card {
  width: 320px;
}
.card:hover {
  border-radius: 20px;
  background-color: aliceblue;
}

.card:last-child {
  margin-right: 0;
}

.card-image {
  border-top-left-radius: 20px;
  border-top-right-radius: 20px;
  width: 100%;
  object-fit: cover;
  height: 220px;
}
</style>
