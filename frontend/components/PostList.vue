<template>
  <div v-for="(post, index) in posts" :key="index" class="q-mb-md">
    <q-card
      :class="isDark ? 'bg-grey-8 text-white' : 'bg-white text-grey-8'"
      style="border-radius: 12px"
    >
      <q-card-section class="q-pa-md">
        <div class="row items-center q-mb-md">
          <q-avatar size="32px" class="q-mr-sm">
            <img :src="post.avatar" />
          </q-avatar>
          <div class="col">
            <div class="text-weight-medium">{{ post.username }}</div>
          </div>

          <q-btn
            flat
            dense
            round
            icon="more_horiz"
            :color="isDark ? 'grey-5' : 'grey-6'"
            size="sm"
          >
            <q-menu>
              <q-list style="min-width: 100px">
                <q-item clickable v-close-popup @click="handleReport(post)">
                  <q-item-section avatar>
                    <q-icon name="flag" />
                  </q-item-section>
                  <q-item-section>Report</q-item-section>
                </q-item>
              </q-list>
            </q-menu>
          </q-btn>
        </div>
        <div v-if="post.image" class="q-mb-md">
          <q-img
            :src="post.image"
            style="border-radius: 8px; max-height: 250px"
            fit="cover"
          />
        </div>

        <div :class="isDark ? 'text-grey-3' : 'text-grey-7'">
          {{ post.description || "No content available" }}
          {{ post.content }}
        </div>

        <!-- Share button in bottom right corner -->
        <div class="row justify-start q-mt-lg text-caption text-grey-6">
          {{ post.timestamp }}
        </div>
        <div class="row justify-end q-mt-sm">
          <q-btn
            flat
            round
            icon="share"
            size="sm"
            :color="isDark ? 'grey-5' : 'grey-7'"
            @click="handleShare(post)"
          />
        </div>
      </q-card-section>
    </q-card>
  </div>
</template>

<script setup>
import { useQuasar } from "quasar";
import { computed } from "vue";

const $q = useQuasar();
const isDark = computed(() => $q.dark.isActive);

const emit = defineEmits(["report", "share"]);

defineProps({
  posts: {
    type: Array,
    required: true,
    default: () => [],
  },
});
const handleReport = (post) => {
  emit("report", post);
  $q.notify({
    message: `Reported post by ${post.username}`,
    color: "negative",
    icon: "flag",
  });
};

const handleShare = (post) => {
  emit("share", post);
  $q.notify({
    message: `Sharing post by ${post.username}`,
    color: "positive",
    icon: "share",
  });
};
</script>
