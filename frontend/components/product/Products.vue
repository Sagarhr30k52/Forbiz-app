<template>
  <div class="row">
    <div class="col col-md-8">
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
              <q-btn
                style="color: white; background-color: #ff7ac6"
                icon-right="arrow_forward"
                label="HABITSGARDEN.COM"
              >
              </q-btn>
              <!-- <q-btn style="display: flex; flex-direction: column">
                <p>habitsgarden.com</p>
                <p>Go to app</p>
              </q-btn> -->
            </div>
          </div>
          <div
            style="
              display: flex;
              justify-content: space-between;
              margin-top: 3rem;
              padding: 0px 100px;
            "
          >
            <div>
              <span style="font-size: 17px; font-weight: 800"
                >4.8 <q-icon name="star"
              /></span>
            </div>
            <q-separator color="orange" vertical />
            <div>
              <span style="font-size: 17px; font-weight: 800">3k+</span>
            </div>
            <q-separator color="orange" vertical />
            <div>
              <span style="font-size: 17px; font-weight: 800">MMO</span>
            </div>
          </div>
        </q-card-section>
        <!-- <q-separator color="orange" vertical/> -->
        <q-card-actions> </q-card-actions>
      </q-card>
      <q-card
        class="my-card text-white shadow-24 rounded-borders"
        style="background: #21222c; width: 96%; margin-top: 20px"
      >
        <q-card-section class="q-pa-md">
          <div class="row">
            <div class="col">
              <div>
                <img
                  style="height: 100%; max-width: 100%"
                  src="https://gamifylist.com/_next/image?url=%2Fimages%2Fapps%2Fhabits-garden%2Fscreenshot1.jpeg&w=1920&q=30"
                  alt="alt"
                />
              </div>
            </div>
            <div class="col">
              <div>
                <img
                  style="height: 100%; max-width: 100%"
                  src="https://gamifylist.com/images/apps/habits-garden/screenshot2.jpeg"
                  alt="alt"
                />
              </div>
            </div>
          </div>
          <div>
            <div
              style="
                display: flex;
                align-items: center;
                flex-direction: row;
                margin-left: 10px;
                margin-bottom: 5px;
              "
            >
              <a style="font-size: 16px; font-weight: 800">About this app</a>
            </div>
            <div>
              <p style="color: #817e80">
                Complete daily quests to get gems and use them to grow a
                wonderful garden. As your consistency grows, you unlock unique
                flowers. Play with your friends on compete against users for the
                leaderboards. Working out, writing, meditation, learning a
                language... Habits Garden makes your new habit fun and easy!
              </p>
            </div>
            <div>
              <div
                style="
                  display: flex;
                  align-items: center;
                  flex-direction: row;
                  margin-left: 10px;
                  margin-bottom: 5px;
                "
              >
                <a style="font-size: 16px; font-weight: 800">Game type</a>
              </div>
              <div>
                <p style="color: #817e80">
                  Habits Garden gamification type is
                  <a
                    style="
                      font-size: 16px;
                      font-weight: 800;
                      color: white;
                      border-bottom: 1px dotted yellow;
                      text-decoration: none;
                    "
                    >MMO</a
                  >
                  level
                  <a
                    style="
                      font-size: 16px;
                      font-weight: 800;
                      color: white;
                      border-bottom: 1px dotted yellow;
                      text-decoration: none;
                    "
                    >3</a
                  >.
                </p>
                <!-- <div class="q-pa-md">
                  <q-badge color="secondary">
                    Model: {{ value }} (-20 to 20, step 4)
                  </q-badge>

                  <q-slider
                    v-model="value"
                    :min="-20"
                    :max="20"
                    :step="4"
                    label
                    :label-value="value + 'px'"
                    label-always
                    color="purple"
                  />
                </div> -->
              </div>
            </div>
          </div>
          <div>
            <div class="container">
              <div class="flex-container">
                <div class="icon-container">
                  <q-icon name="attach_money"></q-icon>
                </div>
                <div class="content">
                  <a
                    href="#"
                    style="
                      font-size: 16px;
                      font-weight: 800;
                      text-decoration: none;
                      color: white;
                    "
                    >Paid app</a
                  >
                  <p style="color: #817e80">
                    Some features require a subscription. Start at $9
                  </p>
                </div>
              </div>
              <div class="flex-container">
                <div class="icon-container">
                  <q-icon name="smartphone"></q-icon>
                </div>
                <div class="content">
                  <a
                    href="#"
                    style="
                      font-size: 16px;
                      font-weight: 800;
                      text-decoration: none;
                      color: white;
                    "
                    >Laptop, Mobile</a
                  >
                  <p style="color: #817e80">
                    Some features require a subscription. Start at $9
                  </p>
                </div>
              </div>
              <div class="flex-container">
                <div class="icon-container">
                  <q-icon name="cake"></q-icon>
                </div>
                <div class="content">
                  <a
                    href="#"
                    style="
                      font-size: 16px;
                      font-weight: 800;
                      text-decoration: none;
                      color: white;
                    "
                    >2022
                  </a>
                  <p style="color: #817e80">
                    Some features require a subscription. Start at $9
                  </p>
                </div>
              </div>
            </div>
          </div>
        </q-card-section>
      </q-card>
    </div>

    <!-- second grid will be showm here -->
    <div class="col-6 col-md-4">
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
        style="
          background: #21222c;
          width: 20rem;
          margin-left: 3rem;
          margin-top: 25px;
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
              <a style="font-size: 17px; font-weight: 600"
                >Stay focused while working</a
              >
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
              <a style="font-size: 17px; font-weight: 600"
                >Imporove daily task completion</a
              >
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
              <a style="font-size: 17px; font-weight: 600"
                >complete daily task</a
              >
              <a style="margin: 8px 0px">3.7*</a>
            </div>
          </div>
        </q-card-section>
      </q-card>
      <q-card
        class="my-card text-white shadow-24 rounded-borders"
        style="
          background: #21222c;
          width: 20rem;
          margin-left: 3rem;
          margin-top: 20px;
          margin-bottom: 20px;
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
            <a style="font-size: 16px; font-weight: 800">What is your goal? </a>
            <!-- <p style="margin-top: 16px; margin-left: 5px">136</p> -->
          </div>
          <div class="row">
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Fself.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Fhealth.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Fcareer.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
          </div>
          <div class="row">
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
            <a class="col goalContainer"
              ><div class="goalSubContainer">
                <div>
                  <img
                    style="height: 35px; max-width: 35px"
                    src="https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=1920&q=30"
                    alt="img1"
                  />
                </div>
                <q-label>Educati...</q-label>
              </div></a
            >
          </div>
          <div style="display: flex; row-gap: 3px"></div>
        </q-card-section>
      </q-card>
    </div>
  </div>
</template>

<script setup></script>

<style scoped>
.review-container {
  border: 2px dotted white;
  padding: 15px;
  text-align: center;
  width: max-content;
  margin: 0 auto;
  border-radius: 10px;
}
.goalContainer {
  display: block;
  text-decoration: none;
  overflow: hidden;
  transition: background-color 0.3s ease, border-radius 0.3s ease;
  height: 80px;
  width: 150px;
}
.goalContainer:hover {
  background-color: rgb(252, 174, 174);
  border-radius: 12px;
}

.goalContainer .goalSubContainer {
  display: flex;
  justify-items: center;
  flex-direction: column;
  align-items: center;
}
.container {
  padding: 20px;
  display: flex;
}

.flex-container {
  display: flex;
  align-items: center;
}

.icon-container {
  background-color: #757171;
  padding: 20px 2 0px;
  border-radius: 10px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  margin-right: 10px;
}

.content {
  flex: 1;
}
</style>
