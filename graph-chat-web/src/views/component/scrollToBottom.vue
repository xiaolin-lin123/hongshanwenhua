n<template>
  <div ref="scrollContainer" :style="{ overflow: 'auto', maxHeight: height }">
    <slot></slot>
  </div>
</template>

<script setup lang="ts">

import {onMounted, ref, watch} from "vue";

const props = defineProps({
  height: {
    type: String,
    default: '200px'
  },
  messageIndex: {
    type: Number,
    default: 1
  },
});

const scrollContainer = ref(null);

const scrollToBottom = () => {
  if (scrollContainer.value) {
    scrollContainer.value.scrollTop = scrollContainer.value.scrollHeight - scrollContainer.value.clientHeight;
  }
};

onMounted(() => {
  scrollToBottom();
  watch(
      () => props.messageIndex,
      () => {
        scrollToBottom();
      }
  );
});

</script>