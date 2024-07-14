<template>
  <div style="padding: 10px 50px; margin-top: 20px;margin-bottom: 30px;">
    <div>
    <q-label style="font-size: 30px; font-weight: 900">Featured Stored</q-label></div>
    <div style="padding:20px 10px">
      <q-icon
        name="arrow_back"
        class="q-mr-md cursor-pointer"
        size="25px" 
        @click="showPreviousCard"
        :disabled="currentIndex === 0"
      />
      <q-icon
        name="arrow_forward"
        class="q-mr-md cursor-pointer"
        size="25px" 
        @click="showNextCard"
        :disabled="currentIndex === cards.length - 1"
      />
    </div>
    <div class="card-container">
      <div
        v-for="(card, index) in cards"
        :key="index"
        class="card"
        :style="cardStyle(index)"
      >
        <div>
          <q-img
            :src="card.image"
            :alt="card.altText"
            class="card-image"
          />
        </div>
        <div style="padding-left:5px;padding-top: 10px">
          <div style="font-size: 20px;">{{
            card.altText
          }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from "vue";

export default {
  setup() {
    const cards = ref([
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look fantastic",
      },
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/1hJLupQVApPkZoJnxWqCxp/2d784954ad8429d8fbbf32b44713dcb3/Shop-Directory-640-x-480-2.jpg?w=1920&q=75",
        altText: "Look Good",
      },
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/zTmWGkQTY7jRBWYwD6SeG/9fe7b34b3e67da6ccf38502a8432ed86/Calvin-Klein.jpg?w=1920&q=75",
        altText: "Look fantastical",
      },
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look fantasts",
      },
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "Look awesome",
      },
      {
        image:
          "https://images.ctfassets.net/4pxjo1vaz7xk/MTY3NzE1OTM0NTgyMzA/a398bdc809ae5cb2706e554c66600450/veromoda-copy.png?w=1920&q=75",
        altText: "look beautiful",
      },
    ]);

    const currentIndex = ref(0);
    const initialDisplayCount = 3;

    const cardStyle = (index) => {
      if (
        index < currentIndex.value ||
        index > currentIndex.value + initialDisplayCount - 1
      ) {
        return {
          width: "0px",
          marginRight: "0px",
          opacity: "0",
        };
      } else {
        return {
          width: "450px",
          marginTop:'30px',
          opacity: "1",
        };
      }
    };

    const showNextCard = () => {
      if (currentIndex.value < cards.value.length - 1) {
        currentIndex.value++;
      }
    };

    const showPreviousCard = () => {
      if (currentIndex.value > 0) {
        currentIndex.value--;
      }
    };


    onMounted(() => {
      if (cards.value.length > initialDisplayCount) {
        currentIndex.value = 0; 
      } else {
        currentIndex.value = -1;
      }
    });

    return {
      cards,
      currentIndex,
      initialDisplayCount,
      cardStyle,
      showNextCard,
      showPreviousCard,
    };
  },
};
</script>

<style scoped>
.card-container {
  display: flex;
  flex-wrap:wrap;
  justify-content: space-between;
}

.card {
  width: 320px;
}
.card:hover {
  border-radius: 20px;
  background-color: aliceblue;
}

.card:last-child {
  margin-right: 0;
}

.card-image {
  border-top-left-radius: 20px;
  border-top-right-radius: 20px;
  width: 100%;
  object-fit: cover;
  height: 220px;
}
</style>
