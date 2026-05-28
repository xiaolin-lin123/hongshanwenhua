<template>
  <div class="main">
    <div class="header">
      <div style="font-size: 20px;font-weight: 300">
        牛河梁遗址知识问答
      </div>
    </div>
    <div class="content">
      <scrollToBottom :messageIndex="messageIndex" height="calc(100vh - 240px)">
        <div style="padding: 10px;background: rgba(253,253,253,0);">
          <messageItem v-for="message in messages" :message="message" :deleteMsg="deleteMsg" :retry="retryChat"/>
        </div>
      </scrollToBottom>
      <lay-loading :loading="loading">
        <div class="send-card">
          <div class="input-card">
            <lay-textarea
                ref="inputContainer"
                v-model="input"
                placeholder="我是牛河梁小助手，请输入您的问题"
                style="width:100%"
            >
            </lay-textarea>
          </div>
             <lay-button type="normal" class="send-btn" @click="send">发送</lay-button>
        </div>
      </lay-loading>
    </div>
  </div>
</template>

<script setup lang="ts">

import {onMounted, reactive, ref} from "vue";
import messageItem from './messageItem.vue'
import scrollToBottom from './scrollToBottom.vue'
import Http from "@/api/http";

const messages = reactive([])
const messageIndex = ref(1)
const inputContainer = ref(null)
const input = ref('')
const loading = ref(false)

function send() {
  if (input.value.trim().length === 0) {
    return
  }
  messageIndex.value = messageIndex.value + 1;
  messages.push({
    role: "user",
    content: input.value
  })
  loading.value = true
  Http.post("/chat_message", {
    "input": input.value
  })
      .then((res) => {
        input.value = ''
        messages.push(res.data)
      })
      .finally(() => (loading.value = false));

}
const deleteMsg = ()=>{}
const retryChat = ()=>{}

onMounted(() => {
  inputContainer.value.focus()
});
</script>

<style>
.main {
  border-radius: 20px;
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.2);
  transition: transform 0.3s, box-shadow 0.3s;
}
.header {
  display: flex;
  justify-content: center;
  border-radius: 10px 10px 0 0;
  padding: 20px;
  background: linear-gradient(135deg, #ecb1bb);
  color: #fbfafa;
  border-bottom: 1px solid #f8f4f4;
  font-weight: bold; /* 字体加粗 */
  text-align: center;
  margin: 0 auto;
}
.content {
  display: flex;
  justify-content: space-between;
  flex-direction: column;
  height: calc(100vh - 60px);
  background: rgba(246, 241, 241, 0.02);
  border-radius: 0 0 20px 20px;
}
.send-card {
  backgrounpmnnd: rgba(255, 255, 255, 0.01);
  margin: 0 20px 20px 20px;
  border-radius: 20px;
}
.send-btn{
  margin: 0 auto;
  padding: 20px 50px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  border: none;
  border-radius: 50px; /* 圆角效果 */
  font-family: 'Segoe UI', Roboto, sans-serif;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #ff6b8b 0%, #ffbdc0 100%);
}
.tool-bar {
  display: flex;
  padding: 10px;
}

.tool-btn {
  padding: 5px 20px;
  background: #0eefef;
  border: none;
  border-radius: 20px;
  cursor: pointer;
  transition: background 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}
.tool-btn:hover {
  color: #ffbdc0;
  background: #f8fafb;
}
.input-card {
  height: auto;
  display: flex;
  align-items: flex-end;
  padding: 10px; /* 增加内边距提升空间感 */
  border-radius: 12px; /* 圆角设计 */
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08); /* 柔和阴影增加深度 */
  transition: all 0.3s ease;
  overflow: hidden;
  max-width: 1200px; /* 限制最大宽度 */
  margin: 0 auto; /* 居中显示 */
}
.layui-textarea {
  border: none;
  resize: none;
  padding: 5px;
  overflow: auto; /* 允许滚动 */
  scrollbar-width: none; /* 隐藏滚动条（Firefox） */
  -ms-overflow-style: none; /* 隐藏滚动条（IE 和 Edge） */
}

.layui-textarea::-webkit-scrollbar {
  display: none; /* 隐藏滚动条（WebKit 浏览器） */
}

.setting-btn {
  width: 20px;
  cursor: pointer;
  transition: transform 0.3s ease;
}
.setting-btn:hover {
  transform: scale(1.2);
}
.send-btn {
  width: 40px;
  cursor: pointer;
  transition: transform 0.3s ease;
}
.send-btn:hover {
  transform: scale(1.1);
}

/* ========== 核心修复：右侧用户消息强制黑色字体 ========== */
:deep(.message-right),
:deep(.message-user),
:deep(.bubble-user) {
  color: #000000 !important;
}

</style>