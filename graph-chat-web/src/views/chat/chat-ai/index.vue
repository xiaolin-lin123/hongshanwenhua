<template>
  <div class="home-page">
    <div style="width:100%">
      <chat/>
    </div>
  </div>
</template>
<script setup lang="ts">
import chat from './../../component/chat.vue'
</script>

<style scoped>

.home-page {
  width: 100%;
  height: 100vh;
  //padding: 40px;
  display: flex;
  justify-content: center;
  align-items: center;
  background-image: url("/4.jpg");
  background-size: cover; /* 让图片覆盖整个容器，保持比例 */
  background-repeat: no-repeat; /* 禁止图片重复 */
  background-position: center; /* 图片居中显示 */
}

</style>