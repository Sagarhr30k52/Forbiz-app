<template>
  <div>
    <!-- Header Navigation -->
    <div class="row q-mb-lg">
      <div class="col">
        <q-tabs
        v-model="tab"
        inline-label
        outside-arrows
        mobile-arrows
        :color="isDark ? 'bg-white text-dark' : 'bg-grey-8 text-white'"
      >
        <q-tab v-for="ta in tabs" :name="ta" :label="ta" />
      </q-tabs>
      {{ isDark }}
        <!-- <div class="row q-gutter-lg">
          <q-btn
            flat
            no-caps
            :color="isDark ? 'white' : 'grey-8'"
            label="Trending"
            class="text-weight-medium"
          />
          <q-btn
            flat
            no-caps
            :color="isDark ? 'grey-5' : 'grey-6'"
            label="Staff Picks"
          />
          <q-btn
            flat
            no-caps
            :color="isDark ? 'grey-5' : 'grey-6'"
            label="Answer Time"
          />
          <q-btn
            flat
            no-caps
            :color="isDark ? 'grey-5' : 'grey-6'"
            label="More"
          />
        </div> -->
      </div>
    </div>

    <!-- Trending Cards Grid -->
    <div class="row q-gutter-md q-mb-lg">
      <!-- Card 1 - dc comics -->
      <div class="col-12 col-sm-6">
        <q-card
          class="bg-yellow-9 text-white trending-card"
          style="
            height: 120px;
            border-radius: 12px;
            position: relative;
            overflow: hidden;
          "
        >
          <q-card-section class="absolute-bottom q-pa-md">
            <div class="row items-center">
              <div
                class="bg-yellow-8 rounded-borders q-pa-xs q-mr-sm"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  class="text-black text-weight-bold"
                  style="font-size: 12px"
                  >1</span
                >
              </div>
              <span class="text-weight-medium">dc comics</span>
            </div>
          </q-card-section>
        </q-card>
      </div>

      <!-- Card 2 - deltarune chapter 3 -->
      <div class="col-12 col-sm-6">
        <q-card
          class="bg-brown-7 text-white trending-card"
          style="
            height: 120px;
            border-radius: 12px;
            position: relative;
            overflow: hidden;
          "
        >
          <div class="absolute-top-right q-pa-sm">
            <q-img
              src="https://via.placeholder.com/60x40/grey"
              style="width: 60px; height: 40px; border-radius: 4px"
            />
          </div>
          <q-card-section class="absolute-bottom q-pa-md">
            <div class="row items-center">
              <div
                class="bg-brown-6 rounded-borders q-pa-xs q-mr-sm"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  class="text-white text-weight-bold"
                  style="font-size: 12px"
                  >2</span
                >
              </div>
              <span class="text-weight-medium">deltarune chapter 3</span>
            </div>
          </q-card-section>
        </q-card>
      </div>

      <!-- Card 3 - ateez -->
      <div class="col-12 col-sm-6">
        <q-card
          class="bg-red-9 text-white trending-card"
          style="
            height: 120px;
            border-radius: 12px;
            position: relative;
            overflow: hidden;
          "
        >
          <q-card-section class="absolute-bottom q-pa-md">
            <div class="row items-center">
              <div
                class="bg-red-8 rounded-borders q-pa-xs q-mr-sm"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  class="text-white text-weight-bold"
                  style="font-size: 12px"
                  >3</span
                >
              </div>
              <span class="text-weight-medium">ateez</span>
            </div>
          </q-card-section>
        </q-card>
      </div>

      <!-- Card 4 - aew dynamite -->
      <div class="col-12 col-sm-6">
        <q-card
          class="bg-purple-8 text-white trending-card"
          style="
            height: 120px;
            border-radius: 12px;
            position: relative;
            overflow: hidden;
          "
        >
          <q-card-section class="absolute-bottom q-pa-md">
            <div class="row items-center">
              <div
                class="bg-purple-7 rounded-borders q-pa-xs q-mr-sm"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  class="text-white text-weight-bold"
                  style="font-size: 12px"
                  >4</span
                >
              </div>
              <span class="text-weight-medium">aew dynamite</span>
            </div>
          </q-card-section>
        </q-card>
      </div>
    </div>

    <!-- Communities Promotion Card -->
    <q-card class="bg-purple-6 text-white q-mb-lg" style="border-radius: 12px">
      <q-card-section class="q-pa-lg">
        <h5 class="q-ma-none q-mb-md">Introducing Communities on Tumblr</h5>
        <p class="q-mb-lg" style="line-height: 1.5">
          Communities are public and private spaces you can create on Tumblr—for
          you, your people, and the things you love. Frogs! Daleks! K-pop! The
          possibilities are endless.
        </p>
        <q-btn
          color="black"
          label="Browse communities"
          no-caps
          rounded
          class="text-weight-medium"
          style="padding: 8px 24px"
        />
      </q-card-section>
    </q-card>

    <!-- Sample Post -->
    <q-card
      :class="isDark ? 'bg-grey-8 text-white' : 'bg-white text-grey-8'"
      class="q-mb-md"
      style="border-radius: 12px"
    >
      <q-card-section class="q-pa-md">
        <div class="row items-center q-mb-md">
          <q-avatar size="32px" class="q-mr-sm">
            <img src="https://via.placeholder.com/32x32/666/white?text=V" />
          </q-avatar>
          <div class="col">
            <div class="text-weight-medium">vexheart</div>
          </div>
          <q-btn
            flat
            dense
            round
            icon="more_horiz"
            :color="isDark ? 'grey-5' : 'grey-6'"
            size="sm"
          />
        </div>

        <div class="q-mb-md">
          <q-img
            src="https://via.placeholder.com/500x300/333/666"
            style="border-radius: 8px; max-height: 300px"
            fit="cover"
          />
        </div>
      </q-card-section>
    </q-card>

    <!-- More sample content for scrolling -->
    <div v-for="i in 5" :key="i" class="q-mb-md">
      <q-card
        :class="isDark ? 'bg-grey-8 text-white' : 'bg-white text-grey-8'"
        style="border-radius: 12px"
      >
        <q-card-section class="q-pa-md">
          <div class="row items-center q-mb-md">
            <q-avatar size="32px" class="q-mr-sm">
              <img
                :src="`https://via.placeholder.com/32x32/${
                  ['4CAF50', 'FF9800', '9C27B0', 'F44336', '2196F3'][i - 1]
                }/white?text=${i}`"
              />
            </q-avatar>
            <div class="col">
              <div class="text-weight-medium">user{{ i }}</div>
            </div>
            <q-btn
              flat
              dense
              round
              icon="more_horiz"
              :color="isDark ? 'grey-5' : 'grey-6'"
              size="sm"
            />
          </div>

          <div :class="isDark ? 'text-grey-3' : 'text-grey-7'">
            Sample post content {{ i }}. This is some placeholder text to
            simulate a typical Tumblr post with various content types.
          </div>
        </q-card-section>
      </q-card>
    </div>
  </div>
</template>

<script setup>
const $q = useQuasar()

const isDark = computed(() => $q.dark.isActive)

const tabs = ref(["Trending", "Following"]);
const tab = ref("Trending");
</script>

<style scoped>
.trending-card {
  cursor: pointer;
  transition: transform 0.2s ease;
}

.trending-card:hover {
  transform: translateY(-2px);
}
</style>
