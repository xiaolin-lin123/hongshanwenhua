<template>
  <!-- 最基础的布局结构 -->
  <div class="app-container">
    <!-- 侧边栏 -->
    <div class="sidebar">
      <div class="logo">牛河梁遗址知识图谱</div>

      <!-- 导航按钮 -->
      <div class="nav-buttons">
        <button @click="goToGraph">
          <i class="layui-icon layui-icon-picture"></i>
          <span>知识图谱</span>
        </button>
        <button @click="goToChat">
          <i class="layui-icon layui-icon-dialogue"></i>
          <span>智能问答</span>
        </button>
        <!-- 退出按钮 -->
        <button @click="logout" class="logout-btn">
          <i class="layui-icon layui-icon-login-out"></i>
          <span>退出登录</span>
        </button>
      </div>
    </div>

    <!-- 主内容区 -->
    <div class="content-area">
      <!-- 直接显示内容组件 -->
      <global-content />
    </div>
  </div>
</template>

<script>
// 使用最基础的JavaScript语法，避免TypeScript可能的问题
import GlobalContent from './global/GlobalContent.vue'

export default {
  components: {
    GlobalContent // 确保内容组件被正确注册
  },
  methods: {
    // 知识图谱页面跳转
    goToGraph() {
      window.location.href = '/static/#/knowledge/graph'
    },
    // AI对话页面跳转
    goToChat() {
      window.location.href = '/static/#/chat/chat-ai'
    },
    // 退出登录功能
    logout() {
      // 1. 可选：清除用户相关的本地存储/会话存储
      localStorage.removeItem('token') // 如果有token的话清除
      sessionStorage.clear() // 清除会话存储

      // 2. 弹出确认框（可选）
      if (confirm('确定要退出登录吗？')) {
        // 3. 跳转到登录页面，请根据你的实际登录页面路径修改
        window.location.href = '/static/#/login' // 这里替换为你的登录页面真实路径
      }
    }
  },
  mounted() {
    // 页面加载后确认组件已挂载
    console.log('导航组件已加载')
    console.log('内容组件状态:', this.$options.components.GlobalContent ? '已注册' : '未注册')
  }
}
</script>

<style>
/* 基础样式，确保显示 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app-container {
  display: flex;
  min-height: 100vh;
}

/* 侧边栏样式 - 确保可见 */
.sidebar {
  width: 200px;
  background: #2c3e50;
  color: white;
  display: flex;
  flex-direction: column;
}

.logo {
  padding: 20px;
  text-align: center;
  border-bottom: 1px solid #34495e;
  font-weight: bold;
}

.nav-buttons {
  padding-top: 10px;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.nav-buttons button {
  width: 100%;
  padding: 15px 20px;
  background: none;
  border: none;
  color: white;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.nav-buttons button:hover {
  background: #34495e;
}

.nav-buttons i {
  margin-right: 10px;
}

/* 退出按钮样式 - 区分普通按钮 */
.logout-btn {
  margin-top: auto; /* 推到侧边栏底部 */
  background-color: #e74c3c !important;
}

.logout-btn:hover {
  background-color: #c0392b !important;
}

/* 内容区域 - 确保可见 */
.content-area {
  flex: 1;
  padding: 20px;
  background: #f9f9f9;
}
</style>