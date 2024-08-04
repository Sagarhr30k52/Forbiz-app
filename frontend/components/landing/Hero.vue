<template>
  <!-- <div
    :style="{
      backgroundImage: `url('https://static.tradingview.com/static/bundles/alex-look-768.49e6f0bc631d271f0ec5.webp')`,
      height: '100vh',
      backgroundPosition: 'center',
      backgroundSize: 'cover',
      width: '100%',
    }"
  >
    <div class="container">
      <p style="font-size: 60px;font-weight: 900;">{{ texts[currentTextIndex].title1 }}</p>
      <p style="font-size: 60px;font-weight: 900;">{{ texts[currentTextIndex].title2 }}</p>
      <p style="font-size: 17px;font-weight: 600; width: 24rem;">{{ texts[currentTextIndex].description }}</p>
    </div>
    <div class="container">
      <input type="search" placeholder="Search Market here" />
    </div>
  </div> -->
  <div>
    <q-carousel animated v-model="slide" arrows navigation infinite>
      <q-carousel-slide
        :name="1"
        img-src="https://cdn.quasar.dev/img/mountains.jpg"
      >
        <div class="container">
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title1 }}
          </p>
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title2 }}
          </p>
          <p style="font-size: 17px; font-weight: 600; width: 24rem">
            {{ texts[currentTextIndex].description }}
          </p>
        </div>
      </q-carousel-slide>
      <q-carousel-slide
        :name="2"
        img-src="https://cdn.quasar.dev/img/parallax1.jpg"
      >
        <div class="container">
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title1 }}
          </p>
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title2 }}
          </p>
          <p style="font-size: 17px; font-weight: 600; width: 24rem">
            {{ texts[currentTextIndex].description }}
          </p>
        </div>
      </q-carousel-slide>
      <q-carousel-slide
        :name="3"
        img-src="https://cdn.quasar.dev/img/parallax2.jpg"
      >
        <div class="container">
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title1 }}
          </p>
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title2 }}
          </p>
          <p style="font-size: 17px; font-weight: 600; width: 24rem">
            {{ texts[currentTextIndex].description }}
          </p>
        </div>
      </q-carousel-slide>
      <q-carousel-slide
        :name="4"
        img-src="https://cdn.quasar.dev/img/quasar.jpg"
      >
        <div class="container">
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title1 }}
          </p>
          <p style="font-size: 60px; font-weight: 900">
            {{ texts[currentTextIndex].title2 }}
          </p>
          <p style="font-size: 17px; font-weight: 600; width: 24rem">
            {{ texts[currentTextIndex].description }}
          </p>
          <input type="search" placeholder="Search Market here" />
        </div>
        <div class="container search-container">
      <input type="search" placeholder="Search Market here" />
    </div>
      </q-carousel-slide>
    </q-carousel>
    
  </div>
</template>

<script>
export default {
  name: "NavBar",
  data() {
    return {
      slide: 1,
      texts: [
        {
          title1: "Look first",
          title2: "Then leap",
          description:
            "Explore the world of trading with our comprehensive tools and insights.",
        },
        {
          title1: "Look before",
          title2: "Leap boldly",
          description:
            "Join a community of traders who are changing the way we approach financial markets.",
        },
        {
          title1: "Then text",
          title2: "Then boldly",
          description:
            "Stay informed with real-time market updates and expert analysis.",
        },
      ],
      currentTextIndex: 0,
    };
  },
  computed: {
    currentText() {
      return this.texts[this.currentTextIndex];
    },
  },
  mounted() {
    setInterval(this.rotateText, 5000);
  },
  methods: {
    rotateText() {
      this.currentTextIndex = (this.currentTextIndex + 1) % this.texts.length;
    },
  },
};
</script>

<style lang="css">
.container {
  padding: 1px 130px;
  margin-left: 20px;
  color: white;
}

.text-container {
  color: #fff;
  display: flex;
  flex-direction: column;
  text-align: start;
  opacity: 0;
  min-width: min-content;
  max-width: 25rem;
  animation: fadeIn 0.5s forwards;
}

.text-container h1 {
  font-size: 3rem;
  font-weight: bold;
  margin-bottom: 1rem;
}

.text-container p {
  font-size: 18px;
  font-weight: 600;
}

input[type="search"] {
  padding: 1.125rem 2.5rem;
  border-radius: 2rem;
  width: 28%;
  border: none;
  outline: none;
  font-size: 1rem;
}

@keyframes fade {
  0% {
    opacity: 0;
  }
  25% {
    opacity: 1;
  }
  75% {
    opacity: 1;
  }
  100% {
    opacity: 0;
  }
}

.animate-fade {
  animation: fade 5s infinite;
}
</style>
