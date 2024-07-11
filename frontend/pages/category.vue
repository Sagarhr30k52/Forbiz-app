<template>
  <q-page-container>
    <q-page style="background-color: #222">
      <common-container>
        <div class="q-mt-md">
          <!-- <category-category></category-category> -->
          <div>
            <div>
              <q-label class="row q-mb-md">
                <p style="font-size: 2.25rem; font-weight: 900">
                  243 gamification apps to
                </p>
                <p style="margin-left:10px;font-size: 2.25rem; font-weight: 900; color: #ffb86b">
                  expand your knowledge
                </p>
              </q-label>
            </div>
            <div class="card-container">
              <CategoryCard v-for="app in appData" :key="app.id" :app="app" />
            </div>
          </div>
        </div> </common-container
    ></q-page>
  </q-page-container>
</template>

<script setup>
const appData = [
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fduolingo%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Frocksmith%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fwedo-2-0%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fwedo-2-0%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fquizizz%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fduolingo%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fkhan-academy%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fquizizz%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Ffrog-fractions%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fkahoot%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fcodeacademy-go%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fhabits-garden%2Flogo.jpeg&w=1920&q=50",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fduolingo%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fhabits-garden%2Flogo.jpeg&w=1920&q=50",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Frocksmith%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fkhan-academy%2Flogo.jpeg&w=1920&q=30",
  },
  {
    id: 1,
    name: "Habits Garden",
    description: "Learn a new language",
    rating: "4.5 *",
    imageUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fkerbal-space-program%2Fscreenshot1.jpeg&w=1920&q=30",
    logoUrl:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Ffrog-fractions%2Flogo.jpeg&w=1920&q=30",
  },
];
</script>

<style>
.card-container {
  display: flex;
  overflow-x: auto;
  flex-wrap: wrap;
  margin-bottom: 40px;
}
</style>

<!-- <script setup></script>

<style>
.card-container {
  display: flex;
  overflow-x: auto;
  flex-wrap: nowrap;
  padding: 10px;
}

.card {
  /* margin-right: 20px; */
  flex: 0 0 auto;
  width: 350px;
  background-color: #222;
  border-radius: 5px;
}
.card:hover {
  background-color: #111111;
}

.card:last-child {
  margin-right: 0;
}

.card-image {
  border-top-left-radius: 8px;
  border-top-right-radius: 8px;
  width: 100%;
  object-fit: cover;
  height: 200px;
}
</style> -->
