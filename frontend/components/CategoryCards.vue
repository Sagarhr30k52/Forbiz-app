<template>
  <div class="row q-col-gutter-md q-mb-lg items-center">
    <div v-for="(card, index) in cards" :key="index" class="col-xs-12 col-sm-6">
      <q-card
        :class="`bg-${card.color} text-white trending-card`"
        style="
          height: 100px;
          border-radius: 12px;
          overflow: hidden;
          position: relative;
        "
        @click="goToTndustry(card.slug)"
      >
        <q-card-section class="q-pa-md h-full">
          <div class="row items-center justify-between">
            <div class="row items-center">
              <div
                :class="`bg-${card.badgeColor} rounded-borders q-pa-xs q-mr-sm`"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  :class="`text-${card.textColor} text-weight-bold`"
                  style="font-size: 12px"
                >
                  {{ index + 1 }}
                </span>
              </div>
              <span
                class="text-weight-medium"
                :style="isIndustryPage ? 'font-size: 1.5rem;' : ''"
                style="font-size: large"
              >
                {{ card.title }}
              </span>
            </div>
            <!-- Image Icon aligned to the right -->
            <div v-if="card.image" style="width: 60px; height: 60px">
              <q-img
                :src="card.image"
                style="width: 100%; height: 100%; object-fit: contain"
              />
            </div>
          </div>
        </q-card-section>
      </q-card>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
const router = useRouter();
defineProps({
  cards: {
    type: Array,
    required: true,
    default: () => [],
  },
  isIndustryPage: {
    type: Boolean,
    default: false,
  },
});

const goToTndustry = (slug) => {
  if (slug) {
    router.push(`/industry/${slug}`);
  }
};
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
