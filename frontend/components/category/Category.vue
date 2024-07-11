<template>
  <div>
    <div>
      <q-label class="text-white">243 gamification apps to expand your knowledge</q-label>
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
