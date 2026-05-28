<template>
  <lay-container fluid="true" class="page-container">
    <!-- 搜索区域 - 融入背景且居中 -->
    <div class="search-area">
      <lay-row :gutter="16" class="search-row">
        <lay-col :md="10" :sm="20" :xs="24">
          <lay-input
            v-model="searchQuery.name"
            placeholder="请输入节点名称..."
            size="sm"
            :allow-clear="true"
            class="search-input"
          ></lay-input>
        </lay-col>
        <lay-col :md="2" :sm="4" :xs="24" class="btn-group">
          <lay-button
            type="primary"
            size="sm"
            @click="getGraph"
            class="search-btn"
          >
            <i class="layui-icon layui-icon-search"></i> 搜索
          </lay-button>
<!--          <lay-button-->
<!--            size="sm"-->
<!--            @click="toReset"-->
<!--            class="reset-btn"-->
<!--          >-->
<!--&lt;!&ndash;            <i class="layui-icon layui-icon-refresh"></i> 重置&ndash;&gt;-->
<!--          </lay-button>-->
        </lay-col>
      </lay-row>
    </div>

    <!-- 图形展示区域 - 带轻微容器感 -->
    <div class="graph-container">
      <lay-loading :loading="loading" class="loading-wrap">
        <NeoV :data="datasource" :styles="neoStyles" class="neoV-graph"/>
      </lay-loading>
    </div>
  </lay-container>
</template>

<script setup lang="ts">
import {onMounted, ref} from 'vue'
import NeoV from './../../component/NeoV.vue'
import Http from "@/api/http";

const loading = ref(false)
const neoStyles = ref({})
neoStyles.value = {
  width: "100%",
  height: "calc(100vh - 100px)" // 调整高度适配新布局
}
let datasource = ref<any>([])
const searchQuery = ref({
  name: '',
})

function toReset() {
  searchQuery.value = { name: '' }
}

async function getGraph() {
  loading.value = true
  Http.post("/search_name_kg", searchQuery.value)
    .then((res) => { datasource.value = res.data })
    .finally(() => (loading.value = false));
}

onMounted(() => { getGraph() })
</script>

<style scoped>
/* 全局容器样式 */
.page-container {
  padding: 20px;
  background-color: rgba(255, 215, 221, 0.44); /* 浅灰背景 */
  min-height: 100vh;
  box-sizing: border-box;
}

/* 搜索区域样式 - 整体向右移动 */
.search-area {
  margin-bottom: 20px;
  padding: 10px 0;
  display: flex;
  justify-content: flex-start; /* 从左侧开始排列 */
}

/* 搜索行限制最大宽度，通过margin-left控制整体右移幅度 */
.search-row {
  align-items: center; /* 垂直居中对齐 */
  width: 100%;
  max-width: 1000px; /* 限制最大宽度 */
  margin-left: 300px; /* 关键：整体右移的距离，可调整 */
}

/* 输入框样式 - 移除内部左 padding，避免文字右移 */
.search-input {
  width: 100%;
  background-color: rgba(255, 255, 255, 0.85); /* 半透明白色 */
  border: 1px solid #e9ecef;
  border-radius: 4px;
  transition: all 0.3s ease;
  padding: 6px 12px; /* 只保留左右内边距，不额外添加左内边距 */
}

/* 输入框聚焦效果 */
.search-input:focus-within {
  background-color: #fff; /* 聚焦时变为完全不透明 */
  border-color: #f8fafb;
  box-shadow: 0 0 0 2px rgba(244, 244, 244, 0.2);
  outline: none;
}

/* 按钮组样式 - 保持与输入框的协调 */
.btn-group {
  display: flex;
  gap: 10px;
  margin-left: auto; /* 按钮组相对输入框右对齐 */
}

/* 按钮基础样式 */
.search-btn, .reset-btn {
  margin: 0 auto;
  padding: 20px 50px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  position: absolute;
  right: 10%;
  transform: translateX(-50%);
  border: none;
  border-radius: 50px; /* 圆角效果 */
  font-family: 'Segoe UI', Roboto, sans-serif;
  font-size: 16px;
  font-weight: 600;
  background: linear-gradient(135deg, #ff6b8b 0%, #ffbdc0 100%);
}

/* 响应式调整 - 在小屏幕上恢复默认位置 */
@media (max-width: 768px) {
  .search-row {
    margin-left: 0; /* 小屏幕不右移 */
  }
}

/* 按钮组样式 */
.btn-group {
  display: flex;
  gap: 10px;
  //justify-content: center; /* 移除原居中设置 */
  margin-left: auto; /* 关键：自动左边距将按钮推向右方 */
  padding-left: 20px; /* 可根据需要调整这个值控制右移幅度 */
}

.search-btn, .reset-btn {
  padding: 6px 15px;
  border-radius: 4px;
  transition: all 0.2s ease;
}

.search-btn {
  /* 主色调使用红色系渐变 */
  background: linear-gradient(135deg, #ffbdc0 0%, #ecb1bb 100%);
  border-color: #ffbdc0;
  color: #fff;
  /* 圆角增加亲和力 */
  border-radius: 6px;
  /* 轻微阴影增强立体感 */
  box-shadow: 0 2px 5px rgba(255, 64, 64, 0.2);
  /* 文字加粗突出按钮 */
  font-weight: 500;
  /* 按钮内边距调整 */
  padding: 6px 20px;
  /* 过渡动画使交互更流畅 */
  transition: all 0.3s ease;
  /* 防止文字选中 */
  user-select: none;
}

.search-btn:hover {
  background: linear-gradient(135deg, #ff5a5a 0%, #ffbdc0 100%);
  border-color: #ff5a5a;
  box-shadow: 0 4px 8px rgba(255, 64, 64, 0.3);
  transform: translateY(-1px);
}

.search-btn:active {
  transform: translateY(1px);
  box-shadow: 0 1px 3px rgba(255, 64, 64, 0.2);
}

.reset-btn {
  background-color: rgba(255, 255, 255, 0.85);
  border-color: #e9ecef;
  color: #666;
}

.reset-btn:hover {
  background-color: #fff;
  border-color: #f6f6f8;
}

/* 图形容器样式 - 轻微容器感 */
.graph-container {
  width: 100%;
  max-width: 1200px; /* 图形区域也限制最大宽度 */
  margin: 0 auto; /* 图形容器居中 */
  border-radius: 6px;
  background-color: #ecb1bb;
  background-color: rgba(251, 249, 249, 0); /* 略微透明的白色 */
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05); /* 极淡的阴影 */
  overflow: hidden;
  transition: box-shadow 0.3s ease;

}

.graph-container:hover {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08); /* 悬停时增强阴影 */
}

/* 加载状态样式 */
.loading-wrap {
  width: 100%;
  height: 100%;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .page-container {
    padding: 10px;
  }

  .search-area {
    padding: 10px 0;
  }

  .btn-group {
    margin-top: 10px;
    justify-content: center; /* 小屏幕下按钮组也居中 */
  }

  .search-btn, .reset-btn {
    flex: 1;
    min-width: 70px;
  }
}
</style>
