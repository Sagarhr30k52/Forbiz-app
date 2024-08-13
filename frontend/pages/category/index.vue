<template>
  <q-page-container>
    <q-page style="background-color: #222">
      <common-container>
        <div class="q-mt-md">
          <div>
            <div class="card-container">
              <q-label class="row q-mb-md">
                <span style="font-size: 2.25rem; font-weight: 900">
                  243 gamification apps to
                </span>
                <span
                  style="
                    margin-left: 10px;
                    font-size: 2.25rem;
                    font-weight: 900;
                    color: #ffb86b;
                  "
                >
                  expand your knowledge
                </span>
              </q-label>
            </div>
            <div class="card-container">
              SHow all categories here
              <!-- <category-card v-for="app in appData" :key="app.id" :app="app" /> -->
            </div>
          </div>
        </div>
      </common-container></q-page
    >
  </q-page-container>
</template>

<script setup>
// TODO: Show all category here, get it form the store api call and display here.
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
  flex-wrap: wrap;
  justify-content: space-between;
  margin-bottom: 40px;
}

@media only screen and (max-width: 985px) {
  .card-container {
    justify-content: center;
    align-items: center;
  }
}
</style>
