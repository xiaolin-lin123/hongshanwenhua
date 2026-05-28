<template>
  <!-- 全屏登录容器 -->
  <div class="login-wrap">
    <!-- 登录卡片 - 水平垂直居中 -->
    <div class="login-card">
      <!-- 顶部标题 -->
      <div class="login-header">
        <h1 class="login-title">牛河梁遗址知识问答系统</h1>
      </div>

      <!-- 表单区域 -->
      <div class="login-form">
        <!-- 登录/注册选项卡 -->
        <lay-tab type="brief" v-model="method" class="form-tab">
          <lay-tab-item title="登录" id="1">
            <div class="form-content">
              <lay-form-item :label-width="0">
                <lay-input
                  :allow-clear="true"
                  prefix-icon="layui-icon-username"
                  placeholder="用户名"
                  v-model="loginForm.account"
                  class="form-input"
                ></lay-input>
              </lay-form-item>

              <lay-form-item :label-width="0">
                <lay-input
                  :allow-clear="true"
                  prefix-icon="layui-icon-password"
                  placeholder="密码"
                  type="password"
                  v-model="loginForm.password"
                  class="form-input"
                ></lay-input>
              </lay-form-item>

              <lay-checkbox
                v-model="remember"
                skin="primary"
                label="记住密码"
                class="remember-checkbox"
              ></lay-checkbox>

              <lay-form-item :label-width="0">
                <lay-button
                  type="primary"
                  :loading="loging"
                  :fluid="true"
                  loadingIcon="layui-icon-loading"
                  @click="loginSubmit"
                  class="submit-btn"
                >
                  登录
                </lay-button>
              </lay-form-item>
            </div>
          </lay-tab-item>

          <lay-tab-item title="注册" id="2">
            <div class="form-content">
              <lay-form-item :label-width="0">
                <lay-input
                  :allow-clear="true"
                  prefix-icon="layui-icon-username"
                  placeholder="用户名"
                  v-model="loginForm.account"
                  class="form-input"
                ></lay-input>
              </lay-form-item>

              <lay-form-item :label-width="0">
                <lay-input
                  :allow-clear="true"
                  prefix-icon="layui-icon-username"
                  placeholder="昵称"
                  v-model="loginForm.name"
                  class="form-input"
                ></lay-input>
              </lay-form-item>

              <lay-form-item :label-width="0">
                <lay-input
                  :allow-clear="true"
                  prefix-icon="layui-icon-password"
                  placeholder="密码"
                  type="password"
                  v-model="loginForm.password"
                  class="form-input"
                ></lay-input>
              </lay-form-item>

              <lay-checkbox
                v-model="remember"
                skin="primary"
                label="记住密码"
                class="remember-checkbox"
              ></lay-checkbox>

              <lay-form-item :label-width="0">
                <lay-button
                  type="primary"
                  :loading="loging"
                  :fluid="true"
                  loadingIcon="layui-icon-loading"
                  @click="signinSubmit"
                  class="submit-btn"
                >
                  注册
                </lay-button>
              </lay-form-item>
            </div>
          </lay-tab-item>
        </lay-tab>
      </div>
    </div>
  </div>
</template>

<script lang="ts">
import { loginQrcode, verificationImg } from '../../api/module/commone'
import { defineComponent, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../../store/user'
import { layer } from "@layui/layui-vue"
import httpUtil from "@/utils/httpUtil";

export default defineComponent({
  setup() {
    const router = useRouter()
    const userStore = useUserStore()
    const method = ref('1')
    const verificationImgUrl = ref('')
    const loging = ref(false);
    const loginQrcodeText = ref('')
    const remember = ref(false)

    const loginForm = reactive({
      account: '',
      name: '',
      password: '',
    })

    // 登录提交
    const loginSubmit = async () => {
      // 简单验证
      if (!loginForm.account) {
        layer.msg('请输入用户名', { icon: 2 })
        return
      }
      if (!loginForm.password) {
        layer.msg('请输入密码', { icon: 2 })
        return
      }

      loging.value = true;
      try {
        const { data, code, msg } = await httpUtil.post("/api/login", {
          account: loginForm.account,
          password: loginForm.password
        })

        if (code == 200) {
          userStore.token = data
          userStore.loadMenus()
          userStore.loadPermissions()
          router.push('/')
        } else {
          layer.msg(msg, { icon: 2 })
        }
      } catch (error) {
        layer.msg('登录失败，请重试', { icon: 2 })
      } finally {
        loging.value = false
      }
    }

    // 注册提交
    const signinSubmit = async () => {
      // 简单验证
      if (!loginForm.account) {
        layer.msg('请输入用户名', { icon: 2 })
        return
      }
      if (!loginForm.name) {
        layer.msg('请输入昵称', { icon: 2 })
        return
      }
      if (!loginForm.password) {
        layer.msg('请输入密码', { icon: 2 })
        return
      }

      loging.value = true;
      try {
        const { data, code, msg } = await httpUtil.post("/api/sign_in", loginForm)

        if (code == 200) {
          layer.msg('注册成功', { icon: 1 })
          method.value = '1' // 注册成功后切换到登录标签
        } else {
          layer.msg(msg, { icon: 2 })
        }
      } catch (error) {
        layer.msg('注册失败，请重试', { icon: 2 })
      } finally {
        loging.value = false
      }
    }

    const toRefreshImg = async () => {
      const { data, code, msg } = await verificationImg()
      if (code == 200) {
        verificationImgUrl.value = data.data
      } else {
        layer.msg(msg, { icon: 2 })
      }
    }

    const toRefreshQrcode = async () => {
      const { data, code, msg } = await loginQrcode()
      if (code == 200) {
        loginQrcodeText.value = data.data
      } else {
        layer.msg(msg, { icon: 2 })
      }
    }

    return {
      toRefreshQrcode,
      toRefreshImg,
      loginSubmit,
      signinSubmit,
      loginForm,
      remember,
      method,
      loging
    }
  }
})
</script>

<style scoped>
/* 全屏背景容器 */
.login-wrap {
  width: 100vw;
  height: 100vh;
  /* 替换为你的背景图片路径 */
  background-image: url('/public/1.jpg');
  background-repeat: no-repeat;
  background-size: cover;
  background-position: center;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  box-sizing: border-box;
}

/* 登录卡片 - 居中显示 */
.login-card {
  width: 100%;
  max-width: 420px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  padding: 40px 30px;
}

/* 登录标题区域 */
.login-header {
  text-align: center;
  margin-bottom: 30px;
}

.login-title {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin: 0 0 8px 0;
  letter-spacing: 1px;
}

.login-subtitle {
  font-size: 12px;
  color: #666;
  margin: 0;
}

/* 表单区域 */
.login-form {
  width: 100%;
}

/* 选项卡样式 */
.form-tab {
  --layui-tab-brief-active-color: #0277bd;
}

:deep(.form-tab .layui-tab-title) {
  padding: 0;
  margin-bottom: 25px;
  text-align: center;
}

:deep(.form-tab .layui-tab-bar) {
  background-color: #0277bd;
}

/* 表单内容 */
.form-content {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* 输入框样式 */
.form-input {
  --layui-input-height: 44px;
  --layui-input-border-radius: 6px;
  width: 100%;
}

:deep(.form-input .layui-input-wrapper) {
  border: 1px solid #e0e0e0;
  transition: all 0.3s;
}

:deep(.form-input .layui-input-wrapper:focus-within) {
  border-color: #0277bd;
  box-shadow: 0 0 0 3px rgba(2, 119, 189, 0.1);
}

/* 记住密码复选框 */
.remember-checkbox {
  margin-top: 8px;
  font-size: 14px;
  color: #666;
}

/* 提交按钮 */
.submit-btn {
  height: 44px;
  border-radius: 6px;
  font-size: 15px;
  letter-spacing: 1px;
  background-color: #0277bd;
  border: none;
  margin-top: 12px;
}

/* 响应式适配 */
@media (max-width: 480px) {
  .login-card {
    padding: 30px 20px;
  }
}

/* 覆盖layui默认样式 */
:deep(.layui-input-block) {
  margin-left: 0 !important;
}

:deep(.layui-tab-title .layui-this) {
  color: #0277bd !important;
}
</style>