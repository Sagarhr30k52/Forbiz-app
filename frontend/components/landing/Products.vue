<template>
  <div
    class="q-pa-xl row items-start q-gutter-md"
    style="background-color: #222"
  >
    <q-card
      class="my-card text-white shadow-24 rounded-borders"
      style="background: #21222c; width: 44rem"
    >
      <q-card-section class="q-pa-md">
        <div style="display: flex; justify-content: space-between">
          <div style="display: flex; row-gap: 3px">
            <img
              src="https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fhabits-garden%2Flogo.jpeg&w=1920&q=50"
              spinner-color="white"
              class="rounded-borders"
              style="height: 80px; max-width: 80px"
            />
            <div
              style="display: flex; flex-direction: column; margin-left: 10px"
            >
              <a style="font-size: 17px; font-weight: 800">Habits Garden</a>
              <a style="margin: 8px 0px">Build daily habits</a>
              <q-badge
                color="orange"
                text-color="black"
                label="Self-Improvement"
              />
            </div>
          </div>
          <div>
            <q-btn style="display: flex; flex-direction: column">
              <p>habitsgarden.com</p>
              <p>Go to app</p>
            </q-btn>
          </div>
        </div>
        <div style="display: flex; margin-top: 3rem">
          <div>
            <span>4.8 *</span>
            <q-icon name="arrow_back" />
          </div>
          <q-separator color="orange" vertical  />
          <div>
            <span>3k+</span>
          </div>
          <q-separator  color="orange" vertical  />
          <div>
            <span>MMO</span>
          </div>
          <q-separator color="orange" vertical/>
        </div>
      </q-card-section>
      <!-- <q-separator color="orange" vertical/> -->
      <q-card-actions> </q-card-actions>
    </q-card>
    <q-card
      class="my-card text-white shadow-24 rounded-borders"
      style="
        background: #21222c;
        width: 20rem;
        height: 36rem;
        margin-left: 3rem;
      "
    >
      <q-card-section class="q-pa-md">
        <div
          style="
            display: flex;
            align-items: center;
            flex-direction: row;
            margin-left: 10px;
            margin-bottom: 5px;
          "
        >
          <a style="font-size: 16px; font-weight: 800">Ratings and reviews</a>
          <p style="margin-top: 16px; margin-left: 5px">3</p>
        </div>
        <div style="padding: 0px 4px">
          <p style="color: #817e80; font-size: 16px">
            After failing my resolution 100+ times, I finally became a
            consistent person thanks to Habits Garden! Visualizing my success
            with the garden motivates me to keep going. And the daily tasks to
            claim gems are super fun like playing games!
          </p>
          <div style="display: flex; justify-content: flex-end">
            <p style="font-weight: 600">- Joe</p>
          </div>
        </div>
        <div style="padding: 0px 4px">
          <p style="color: #817e80; font-size: 16px">
            Having a lot of fun with Habits Garden and getting some shit done!
          </p>
          <div style="display: flex; justify-content: flex-end">
            <p style="font-weight: 600">- Marc Lou</p>
          </div>
        </div>
        <div style="padding: 0px 6px">
          <p style="color: #817e80; font-size: 16px">
            Nice app! I'm intrinsically motivated to complete my habits every
            day.
          </p>
          <div style="display: flex; justify-content: flex-end">
            <p style="font-weight: 600">- Wonji</p>
          </div>
        </div>
        <div class="review-container">
          <p>Add review for habbits garden</p>
        </div>
      </q-card-section>
    </q-card>

    <q-card
      class="my-card text-white shadow-24 rounded-borders"
      style="background: #21222c; width: 20rem; margin-left: 3rem"
    >
      <q-card-section class="q-pa-md">
        <div
          style="
            display: flex;
            align-items: center;
            flex-direction: row;
            margin-left: 10px;
            margin-bottom: 5px;
          "
        >
          <a style="font-size: 16px; font-weight: 800">Similar apps </a>
          <p style="margin-top: 16px; margin-left: 5px">136</p>
        </div>
     
        <div style="display: flex; row-gap: 3px">
            <img
              src="https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fforest%2Flogo.jpeg&w=1920&q=30"
              spinner-color="white"
              class="rounded-borders"
              style="height: 60px; max-width: 60px"
            />
            <div
              style="display: flex; flex-direction: column; margin-left: 10px"
            >
              <a style="font-size: 17px; font-weight: 600">Stay focused while working</a>
              <a style="margin: 8px 0px">5.3*</a>
         
            </div>
          </div>
          <div style="display: flex; row-gap: 3px">
            <img
              src="https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fremember-the-milk%2Flogo.jpeg&w=1920&q=30"
              spinner-color="white"
              class="rounded-borders"
              style="height: 60px; max-width: 60px"
            />
            <div
              style="display: flex; flex-direction: column; margin-left: 10px"
            >
              <a style="font-size: 17px; font-weight: 600">Imporove daily task completion</a>
              <a style="margin: 8px 0px">4.2*</a>
     
            </div>
          </div>
          <div style="display: flex; row-gap: 3px">
            <img
              src="https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fepic-win%2Flogo.jpeg&w=1920&q=30"
              spinner-color="white"
              class="rounded-borders"
              style="height: 60px; max-width: 60px"
            />
            <div
              style="display: flex; flex-direction: column; margin-left: 10px"
            >
              <a style="font-size: 17px; font-weight: 600">complete daily task</a>
              <a style="margin: 8px 0px">3.7*</a>
          
            </div>
          </div>
      </q-card-section>
    </q-card>
  </div>
</template>

<script>
export default {};
</script>

<style scoped>
.review-container {
  border: 2px dotted white;
  padding: 15px;
  text-align: center;
  width: max-content;
  margin: 0 auto;
  border-radius: 10px;
}
</style>
