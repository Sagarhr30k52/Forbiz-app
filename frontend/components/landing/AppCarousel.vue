<template>
  <div style="padding: 10px 50px; margin-top: 20px; margin-bottom: 30px">
    <div class="text-h4 text-weight-bolder">
      {{ props.featuredData.application_details.title }}
    </div>
    <div class="text-h6 text-body2 q-my-sm">
      {{ props.featuredData.application_details.sub_title }}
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
          style="border-radius: 1.5rem"
        >
          <q-carousel-slide
            v-for="row in desktopFeaturedStore"
            :name="row.id"
            :key="row.id"
            class="column no-wrap"
          >
            <div
              class="row fit justify-between items-center q-gutter-md q-col-gutter no-wrap"
            >
              <q-card
                v-for="(app, i) in row.application_details.applications"
                :key="i"
                class="col-md bg-grey-1"
                flat
                style="border-radius: 1.5rem"
              >
                <q-img
                  :src="app.details.logo"
                  :alt="app.details.name"
                  class="card-image"
                />
                <q-card-section>
                  <div class="text-h6">
                    {{ app.details.name }}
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
          style="border-radius: 1.5rem; height: auto"
        >
          <q-carousel-slide
            v-for="row in props.featuredData.application_details.applications"
            :name="row.details.id"
            :key="row.details.id"
            class="flex-center"
          >
            <div class="text-center">
              <q-card flat class="bg-grey-1" style="border-radius: 1.5rem">
                <q-img
                  :src="row.details.logo"
                  :alt="row.name"
                  class="card-image"
                />
                <q-card-section>
                  <div class="text-h5">
                    {{ row.details.name }}
                  </div>
                </q-card-section>
              </q-card>
            </div>
          </q-carousel-slide>
        </q-carousel>
      </div>
    </div>
    <div class="text-body2 q-my-sm">
      <!-- TODO: Optimize this -->
      <a
        v-if="props.featuredData.application_details.link"
        :href="props.featuredData.application_details.link"
        style="text-decoration: none"
        >{{ props.featuredData.application_details.footer }}
        <q-icon name="trending_flat" />
      </a>
      <span v-else>{{ props.featuredData.application_details.footer }}</span>
    </div>
  </div>
</template>

<script setup>
const props = defineProps(["featuredData"]);

const desktopFeaturedStore = computed(() => {
  if (props.featuredData) {
    const { application_details } = props.featuredData;
    const { applications } = application_details;

    // Split applications into chunks of 3
    const chunkedApplications = [];
    for (let i = 0; i < applications.length; i += 3) {
      chunkedApplications.push(applications.slice(i, i + 3));
    }

    // Map the chunked applications to the desired format
    return chunkedApplications.map((chunk, index) => ({
      id: index + 1, // Assuming id is sequential
      application_details: {
        title: application_details.title,
        sub_title: application_details.sub_title,
        footer: application_details.footer,
        link: application_details.link,
        applications: chunk,
      },
    }));
  }
  return [];
});

const slide = ref(1);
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
