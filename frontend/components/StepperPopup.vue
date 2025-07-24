<template>
  <q-dialog v-model="mainStore.openSteperPopup" persistent>
    <q-card
      bordered
      flat
      class="q-my-md rounded-borders"
      :class="isDark ? 'bg-grey-9 text-white' : 'bg-white text-black'"
      style="width: 500px; max-width: 95vw"
    >
      <q-stepper
        v-model="step"
        header-nav
        ref="stepper"
        color="light-blue-6"
        animated
        :dark="isDark"
      >
        <!-- Steps content remains the same -->
        <q-step
          :name="1"
          title="Enter Url"
          icon="settings"
          :done="step > 1"
          :color="step > 1 ? 'light-blue-6' : undefined"
        >
          <div class="row justify-center">
            <div class="col-12">
              <q-input
                outlined
                v-model="url"
                label="URL"
                :dark="isDark"
                filled
                dense
                :rules="[(val) => !!val || 'URL is required']"
                lazy-rules
              />
            </div>
          </div>
        </q-step>

        <q-step
          :name="2"
          title="Create post"
          icon="create_new_folder"
          :done="step > 2"
          :dark="isDark"
        >
          <div class="q-gutter-md">
            <div class="row justify-center">
              <div class="col-12">
                <q-form class="mt-md">
                  <div class="row q-col-gutter-md">
                    <!-- Input fields remain the same -->
                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.title"
                        label="Title"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>

                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.channel"
                        label="Channel"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>

                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.type"
                        label="Type"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>

                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.owner"
                        label="Owner"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>

                    <div class="col-12">
                      <q-input
                        outlined
                        v-model="form.description"
                        type="textarea"
                        label="Description"
                        :dark="isDark"
                        filled
                        dense
                        rows="3"
                      />
                    </div>

                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.category"
                        label="Category"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>

                    <div class="col-12 col-md-6">
                      <q-input
                        outlined
                        v-model="form.posting_time"
                        label="Posting Time YYYY-MM-DD"
                        mask="####-##-##"
                        :dark="isDark"
                        filled
                        dense
                      />
                    </div>
                  </div>
                </q-form>
              </div>
            </div>
          </div>
        </q-step>

        <template v-slot:navigation>
          <q-stepper-navigation class="row justify-end">
            <div class="col-auto q-gutter-sm">
              <q-btn
                flat
                color="negative"
                @click="mainStore.toggleSteperPopup()"
                label="Cancel"
              />
              <q-btn
                v-if="step > 1"
                flat
                @click="$refs.stepper.previous()"
                label="Back"
                :color="isDark ? 'white' : 'dark'"
              />
              <q-btn
                @click="$refs.stepper.next()"
                color="light-blue-6"
                :label="step === 2 ? 'Submit Post' : 'Continue'"
                :disable="step === 1 && !url"
              />
            </div>
          </q-stepper-navigation>
        </template>
      </q-stepper>
    </q-card>
  </q-dialog>
</template>

<script setup>
import { ref, computed } from "vue";
import { useQuasar } from "quasar";
import { useMainStore } from "../store/main";

const $q = useQuasar();
const mainStore = useMainStore();

// Theme handling
const isDark = computed(() => $q.dark.isActive);

const step = ref(1);
const url = ref("");

const form = ref({
  title: "",
  channel: "",
  type: "",
  owner: "",
  description: "",
  category: "",
  posting_time: "",
});
</script>
