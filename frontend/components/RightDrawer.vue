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

        <div v-if="appStore.postTypes.length > 0">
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
        <div v-else class="text-center q-py-md">
          <p>No blogs for now</p>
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
