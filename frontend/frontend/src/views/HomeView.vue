<script setup>
import { ref } from 'vue';

const prompt = ref();
const answer = ref('');
const isLoading = ref(false);

const sendRequest = async () => {
  if (!prompt.value) return;
  isLoading.value = true;

  await fetch("http://0.0.0.0:8000/prompt/", {
    method: "POST",
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ prompt: prompt.value }),
  })
  .then(response => response.json())
  .then(data => {
    isLoading.value = false;
    writeAnswer(data);
  });
}

const writeAnswer = (data) => {
  let dataArray = data.split("");
  let i = 0;
  let length = dataArray.length;
  setInterval(() => {
    if (i == length) return;
      answer.value += dataArray[i];
      i++;
    }, 10)
}
</script>

<template>
  <div class="h-1/10 flex justify-center bg-black navbar" style="height: 10dvh">
    <div class="text-green-200 flex text-3xl font-bold">BKatzGPT</div>
  </div>
  <div v-if="answer" class="h-7/10 flex justify-center bg-black answer" style="height: 70dvh">
    <div class="text-md text-white w-9/10 md:w-2/3 lg:w-1/2">{{ answer }}</div>
  </div>
  <div class="searchbar flex bg-black justify-center items-center" :style="answer ? 'height: 20dvh' : 'height: 90dvh'">
    <input v-model="prompt" type="search" placeholder="Ask anything" name="searchbar" id="searchbar" class="px-3 rounded-full bg-white border h-12 w-7/10 md:w-1/2">
    <button v-if="!isLoading" @click="sendRequest" class="bg-green-200 h-12 ms-2 px-8 rounded-full">🐱</button>
    <button v-else class="bg-green-200 h-12 ms-2 px-8 rounded-full"><img src="../components/icons/spinner.svg"></button>
  </div>
</template>

<style scoped>
.answer {
  overflow: scroll;
  white-space: pre-wrap;
}
</style>
