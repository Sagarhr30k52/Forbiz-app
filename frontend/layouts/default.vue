<template>
  <q-layout view="hHh lpR lFf" :class="isDark ? 'bg-grey-10' : 'bg-grey-1'">
    <!-- Mobile Header -->
    <q-header v-if="$q.screen.lt.md" :class="isDark ? 'bg-grey-9' : 'bg-white'" class="q-py-sm">
      <q-toolbar>
        <q-btn
          flat
          dense
          round
          icon="menu"
          :color="isDark ? 'white' : 'grey-8'"
          @click="leftDrawerOpen = !leftDrawerOpen"
        />
        <q-toolbar-title :class="isDark ? 'text-white' : 'text-grey-8'" class="text-center">
          <span style="font-weight: bold; letter-spacing: 2px;">tumblr</span>
        </q-toolbar-title>
        <q-btn flat dense round icon="search" :color="isDark ? 'white' : 'grey-8'" />
      </q-toolbar>
    </q-header>

    <!-- Mobile Drawer -->
    <q-drawer
      v-if="$q.screen.lt.md"
      v-model="leftDrawerOpen"
      :class="isDark ? 'bg-grey-9' : 'bg-grey-2'"
      overlay
      behavior="mobile"
      side="left"
      width="280"
    >
      <div class="q-pa-md">
        <!-- Logo/Brand -->
        <div class="text-center q-mb-xl">
          <h4 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none" style="font-weight: bold; letter-spacing: 2px;">
            tumblr
          </h4>
        </div>

        <!-- Navigation Menu -->
        <div class="q-gutter-sm">
          <q-btn
            flat
            no-caps
            align="left"
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            class="full-width q-py-md"
            style="justify-content: flex-start;"
          >
            <q-icon name="explore" class="q-mr-md" size="20px" />
            Explore
          </q-btn>
          
          <q-btn
            flat
            no-caps
            align="left"
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            class="full-width q-py-md"
            style="justify-content: flex-start;"
          >
            <q-icon name="groups" class="q-mr-md" size="20px" />
            Communities
          </q-btn>
          
          <q-btn
            flat
            no-caps
            align="left"
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            class="full-width q-py-md"
            style="justify-content: flex-start;"
          >
            <q-icon name="palette" class="q-mr-md" size="20px" />
            Change palette
          </q-btn>

          <!-- Theme Toggle -->
          <q-btn
            flat
            no-caps
            align="left"
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            class="full-width q-py-md"
            style="justify-content: flex-start;"
            @click="toggleTheme"
          >
            <q-icon :name="isDark ? 'light_mode' : 'dark_mode'" class="q-mr-md" size="20px" />
            {{ isDark ? 'Light' : 'Dark' }} Mode
          </q-btn>
        </div>

        <!-- Sign up / Log in buttons -->
        <div class="q-mt-xl q-gutter-sm">
          <q-btn
            color="light-blue-6"
            label="Sign up"
            no-caps
            rounded
            class="full-width q-py-sm"
            style="font-weight: 500;"
          />
          <q-btn
            flat
            label="Log in"
            no-caps
            :class="isDark ? 'text-grey-4' : 'text-grey-7'"
            class="full-width q-py-sm"
            style="font-weight: 500;"
          />
        </div>
      </div>
    </q-drawer>

    <q-page-container>
      <q-page class="flex flex-center" :style="$q.screen.lt.md ? 'min-height: 100vh; padding: 0;' : 'min-height: 100vh; padding: 0 40px;'">
        <!-- Desktop Centered Container -->
        <div v-if="$q.screen.gt.sm" class="row no-wrap" style="width: 100%; max-width: 1200px; height: 100vh; overflow: hidden;">
          <!-- Left Sidebar - Desktop Only -->
          <div :class="isDark ? 'bg-grey-9' : 'bg-grey-2'" style="width: 280px; min-height: 100vh;">
            <div class="q-pa-md">
              <!-- Logo/Brand -->
              <div class="text-center q-mb-xl">
                <h4 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none" style="font-weight: bold; letter-spacing: 2px;">
                  NZ
                </h4>
              </div>

              <!-- Navigation Menu -->
              <div class="q-gutter-sm">
                <q-btn
                  flat
                  no-caps
                  align="left"
                  :class="isDark ? 'text-grey-4' : 'text-grey-7'"
                  class="full-width q-py-md"
                  style="justify-content: flex-start;"
                >
                  <q-icon name="explore" class="q-mr-md" size="20px" />
                  Explore
                </q-btn>
                
                <q-btn
                  flat
                  no-caps
                  align="left"
                  :class="isDark ? 'text-grey-4' : 'text-grey-7'"
                  class="full-width q-py-md"
                  style="justify-content: flex-start;"
                >
                  <q-icon name="groups" class="q-mr-md" size="20px" />
                  Communities
                </q-btn>
                
                <q-btn
                  flat
                  no-caps
                  align="left"
                  :class="isDark ? 'text-grey-4' : 'text-grey-7'"
                  class="full-width q-py-md"
                  style="justify-content: flex-start;"
                >
                  <q-icon name="palette" class="q-mr-md" size="20px" />
                  Change palette
                </q-btn>

                <!-- Theme Toggle -->
                <q-btn
                  flat
                  no-caps
                  align="left"
                  :class="isDark ? 'text-grey-4' : 'text-grey-7'"
                  class="full-width q-py-md"
                  style="justify-content: flex-start;"
                  @click="toggleTheme"
                >
                  <q-icon :name="isDark ? 'light_mode' : 'dark_mode'" class="q-mr-md" size="20px" />
                  {{ isDark ? 'Light' : 'Dark' }} Mode
                </q-btn>
                <!-- <CommonThemeToggleButton /> -->
              </div>

              <!-- Sign up / Log in buttons -->
              <div class="q-mt-xl q-gutter-sm">
                <q-btn
                  color="light-blue-6"
                  label="Sign up"
                  no-caps
                  rounded
                  class="full-width q-py-sm"
                  style="font-weight: 500;"
                />
                <q-btn
                  flat
                  label="Log in"
                  no-caps
                  :class="isDark ? 'text-grey-4' : 'text-grey-7'"
                  class="full-width q-py-sm"
                  style="font-weight: 500;"
                />
              </div>
            </div>
          </div>

          <!-- Main Content Area - Desktop -->
          <div :class="isDark ? 'bg-grey-10' : 'bg-grey-1'" class="col" style="height: 100vh; overflow-y: auto;">
            <div class="q-pa-md" style="max-width: 600px; margin: 0 auto;">
              <NuxtLoadingIndicator />
              <slot />
            </div>
          </div>

          <!-- Right Sidebar - Desktop Only -->
          <div :class="isDark ? 'bg-grey-9' : 'bg-grey-2'" style="width: 320px; min-height: 100vh; overflow-y: auto;">
            <div class="q-pa-md">
              <!-- Trending Blogs Section -->
              <div class="q-mb-lg">
                <h6 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-mb-md q-mt-none">Trending Blogs</h6>
                
                <div class="q-gutter-sm">
                  <div class="row items-center q-py-sm">
                    <q-avatar size="32px" class="q-mr-sm">
                      <img src="https://via.placeholder.com/32x32/4CAF50/white?text=B" />
                    </q-avatar>
                    <div class="col">
                      <div :class="isDark ? 'text-white' : 'text-grey-8'" class="text-weight-medium" style="font-size: 14px;">
                        britneyspears
                      </div>
                      <div :class="isDark ? 'text-grey-5' : 'text-grey-6'" style="font-size: 12px;">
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

                  <div class="row items-center q-py-sm">
                    <q-avatar size="32px" class="q-mr-sm">
                      <img src="https://via.placeholder.com/32x32/FF9800/white?text=H" />
                    </q-avatar>
                    <div class="col">
                      <div :class="isDark ? 'text-white' : 'text-grey-8'" class="text-weight-medium" style="font-size: 14px;">
                        haveyoureadthis
                      </div>
                      <div :class="isDark ? 'text-grey-5' : 'text-grey-6'" style="font-size: 12px;">
                        Have You Read Thi...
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

                  <div class="row items-center q-py-sm">
                    <q-avatar size="32px" class="q-mr-sm">
                      <img src="https://via.placeholder.com/32x32/9C27B0/white?text=K" />
                    </q-avatar>
                    <div class="col">
                      <div :class="isDark ? 'text-white' : 'text-grey-8'" class="text-weight-medium" style="font-size: 14px;">
                        kidmograph
                      </div>
                      <div :class="isDark ? 'text-grey-5' : 'text-grey-6'" style="font-size: 12px;">
                        KIDMOGRAPH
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

                  <div class="row items-center q-py-sm">
                    <q-avatar size="32px" class="q-mr-sm">
                      <img src="https://via.placeholder.com/32x32/F44336/white?text=M" />
                    </q-avatar>
                    <div class="col">
                      <div :class="isDark ? 'text-white' : 'text-grey-8'" class="text-weight-medium" style="font-size: 14px;">
                        muttsandmusteldae
                      </div>
                      <div :class="isDark ? 'text-grey-5' : 'text-grey-6'" style="font-size: 12px;">
                        and Maya!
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
                  style="font-size: 14px;"
                />
              </div>

              <!-- Sponsored Section -->
              <div class="q-mb-lg">
                <div class="row items-center justify-between q-mb-md">
                  <h6 :class="isDark ? 'text-white' : 'text-grey-8'" class="q-ma-none">Sponsored</h6>
                  <q-btn flat dense round icon="more_horiz" :color="isDark ? 'grey-5' : 'grey-6'" size="sm" />
                </div>
                
                <div :class="isDark ? 'bg-grey-8' : 'bg-grey-3'" class="rounded-borders q-pa-md">
                  <div :class="isDark ? 'text-grey-4' : 'text-grey-7'" style="font-size: 12px;">
                    Advertisement content here
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Mobile Content Area - Full Width -->
        <div v-else :class="isDark ? 'bg-grey-10' : 'bg-grey-1'" class="full-width" style="min-height: 100vh;">
          <div class="q-pa-md">
            <NuxtLoadingIndicator />
            <slot />
          </div>
        </div>
      </q-page>
    </q-page-container>
  </q-layout>
</template>

<script setup>
const $q = useQuasar();

// Mobile drawer state
const leftDrawerOpen = ref(false)

const toggleTheme = () => {
  $q.dark.set(!$q.dark.isActive)
  localStorage.setItem('dark-mode', $q.dark.isActive ? 'true' : 'false')
}

const isDark = computed(() => $q.dark.isActive)
</script>