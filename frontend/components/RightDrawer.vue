<template>
  <div
    :class="isDark ? 'bg-grey-9' : 'bg-grey-2'"
    style="width: 320px; min-height: 100vh; overflow-y: auto"
  >
    <div class="q-pa-md">
      <!-- Trending Blogs Section -->
      <div class="q-mb-lg">
        <h6
          :class="isDark ? 'text-white' : 'text-grey-8'"
          class="q-mb-md q-mt-none"
        >
          Trending Blogs
        </h6>

        <div class="q-gutter-sm">
          <div
            v-for="(item, index) in appStore.postTypes"
            :key="item.id"
            class="row items-center q-py-sm"
          >
            <q-avatar size="32px" class="q-mr-sm">
              <img :src="item.logo" />
            </q-avatar>
            <div class="col">
              <div
                :class="isDark ? 'text-white' : 'text-grey-8'"
                class="text-weight-medium"
                style="font-size: 14px"
              >
                {{ item.name }}
              </div>
              <div
                :class="isDark ? 'text-grey-5' : 'text-grey-6'"
                style="font-size: 12px"
              >
                Britney Spears |...
              </div>
            </div>
            <q-btn
              flat
              dense
              color="light-blue-6"
              label="Follow"
              no-caps
              size="sm"
              class="q-ml-sm"
            />
          </div>
        </div>

        <q-btn
          flat
          no-caps
          color="light-blue-6"
          label="Show more blogs"
          class="q-mt-md"
          style="font-size: 14px"
        />
      </div>

      <!-- Sponsored Section -->
      <div class="q-mb-lg">
        <div class="row items-center justify-between q-mb-md">
          <h6 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none">
            Sponsored
          </h6>
          <q-btn
            flat
            dense
            round
            icon="more_horiz"
            :color="isDark ? 'grey-5' : 'grey-6'"
            size="sm"
          />
        </div>

        <div
          :class="isDark ? 'bg-grey-8' : 'bg-grey-3'"
          class="rounded-borders q-pa-md"
        >
          <div
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            style="font-size: 12px"
          >
            Advertisement content here
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAppStore } from "~/store/appStore";
defineProps({
  isDark: {
    type: Boolean,
    required: true,
  },
});

const appStore = useAppStore();

onMounted(async () => {
  await appStore.getPostTypeFromAPI();
});
</script>
