<template>
  <div class="login-main">
    <div class="login-container">
      <div class="login-side">
        <div class="login-bg-title">
          <div style="display: flex;justify-content: center;align-items: center">
            <h1 style="letter-spacing: 4px;font-weight: 700;font-size: 30px">牛河梁遗址问答系统</h1>
          </div>

          <img src="/images/login2.jpg" style="width: 340px;margin-top: 20px"/>
        </div>
      </div>

      <div class="login-ID">
        <div style="font-size: 22px; margin-bottom: 15px; margin-top: 5px">
          🎯 <span style="font-size: 16px">LOGIN</span>
        </div>

        <lay-tab type="brief" v-model="loginForm.type">
          <lay-tab-item title="登录" id="1">
            <div style="height: 260px;display: flex;flex-direction: column">

              <lay-input
                  style=""
                  prefix-icon="layui-icon-username"
                  placeholder="账号"
                  v-model="loginForm.account"
              />

              <div style="display: inline-block;margin-top: 24px">
                <lay-input
                    style=""
                    prefix-icon="layui-icon-password"
                    placeholder="密码"
                    v-model="loginForm.password"
                    type="password"
                />
              </div>

              <lay-button style="margin-top: 24px" type="normal" :loading="loging" :fluid="true"
                          loadingIcon="layui-icon-loading" @click="submit">登录
              </lay-button>

              <div style="font-size: 12px;color: #6c6c6c">

                <lay-checkbox v-model="agree" skin="primary">
                  同意《<a style="text-decoration: underline;">用户协议</a>》《<a
                    style="text-decoration: underline;">隐私政策</a>》
                </lay-checkbox>
              </div>
            </div>
          </lay-tab-item>
          <lay-tab-item title="注册" id="2">
            <div style="height: 260px;display: flex;flex-direction: column">
              <div style="display: flex;align-items: center">
                <div style="margin-right: 20px;margin-top: 2px;font-weight: 600">用户类型：</div>
                <lay-radio v-model="loginForm.role" :value="'1'" label="学生"></lay-radio>
                <lay-radio v-model="loginForm.role" :value="'2'" label="教师"></lay-radio>
              </div>
              <lay-input
                  style="margin-top: 12px"
                  prefix-icon="layui-icon-username"
                  placeholder="账号"
                  v-model="loginForm.account"
              />

              <lay-input
                  style="margin-top: 12px"
                  prefix-icon="layui-icon-password"
                  placeholder="密码"
                  v-model="loginForm.password"
                  type="password"
              />
              <lay-button style="margin-top: 24px" type="danger" :loading="loging" :fluid="true"
                          loadingIcon="layui-icon-loading" @click="submit">注册
              </lay-button>
              <div style="font-size: 12px;color: #6c6c6c">
                <lay-checkbox v-model="agree" skin="primary">
                  同意《<a style="text-decoration: underline;">用户协议</a>》《<a
                    style="text-decoration: underline;">隐私政策</a>》
                </lay-checkbox>
              </div>
            </div>
          </lay-tab-item>
        </lay-tab>
        <lay-line style="margin: 34px 0;">用户须知</lay-line>
        <div style="width: 100%;text-align: center;color: #676767">此网站仅用于内部学习使用，请勿用于非法用途</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {layer} from "@layui/layui-vue"
import {onMounted, reactive, ref} from "vue";

const props = defineProps({
  login: {
    type: Function,
  },
  sign_in: {
    type: Function,
  }
});

const loginForm = reactive(({
  type: '1',
  role: '1'
}))
const agree = ref(false)

function submit() {
  if (
      loginForm['account'] === undefined ||
      loginForm['account'].length === 0
  ) {
    layer.msg('请填写正确的账号', {icon: 3})
    return;
  }
  if (
      loginForm['password'] === undefined ||
      loginForm['password'].length === 0
  ) {
    layer.msg('请输入密码', {icon: 3})
    return;
  }
  if (!agree.value) {
    layer.msg('请勾选同意《用户协议》《隐私政策》', {icon: 3})
    return;
  }

  // 登录
  if (loginForm.type === '1') {
    props.login(loginForm)
  } else if (loginForm.type === '2') {
    // 注册
    props.sign_in(loginForm)
  }
}

onMounted(() => {
});
</script>

<style scoped>

.login-main {
  position: relative;
  display: block;
}

.login-container {
  position: relative;
  overflow: hidden;
  width: 940px;
  height: 540px;
  max-width: calc(100vw - 28px);
  border-radius: 4px;
  background: hsla(0, 0%, 100%, 0.5);
  backdrop-filter: blur(30px);
  display: flex;
  box-shadow: 6px 6px 12px 4px rgba(0, 0, 0, 0.1);
}

.login-side {
  padding: 40px 20px 20px;
  flex: 1;
  height: 100%;
}

.login-bg-title {
  flex: 1;
  height: 84%;
  color: #724ebf;
  text-align: center;
  background-repeat: no-repeat;
  background-position: bottom;
  background-size: contain;
  text-align: center;
  min-width: 200px;
}

.login-ID {
  padding: 20px 30px;
  width: 470px;
  background: #f5f5f5;
}

.login-container .layui-tab-head {
  background: transparent;
}

.login-container .layui-input-wrapper {
  margin-top: 10px;
  margin-bottom: 10px;
}

.login-container .layui-input-wrapper {
  margin-top: 12px;
  margin-bottom: 12px;
}

.login-container .assist {
  margin-top: 5px;
  margin-bottom: 5px;
  letter-spacing: 2px;
}

.login-container .layui-btn {
  margin: 10px 0px 10px 0px;
  letter-spacing: 2px;
  height: 40px;
}

.login-container .layui-line-horizontal {
  letter-spacing: 2px;
  margin-bottom: 34px;
  margin-top: 24px;
}

.other-ways {
  display: flex;
  justify-content: space-between;
  margin: 0;
  padding: 0;
  list-style: none;
  font-size: 14px;
  font-weight: 400;
}

.other-ways li {
  width: 100%;
}

.line-container {
  justify-content: center;
  align-items: center;
  text-align: center;
  cursor: pointer;
}

.line-container .icon {
  height: 28px;
  width: 28px;
  margin-right: 0;
  vertical-align: middle;
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 1px 2px 0 rgb(9 30 66 / 4%), 0 1px 4px 0 rgb(9 30 66 / 10%),
  0 0 1px 0 rgb(9 30 66 / 10%);
}

.line-container .text {
  display: block;
  margin: 12px 0 0;
  font-size: 12px;
  color: #8592a6;
}

:deep(.layui-tab-title .layui-this) {
  background-color: transparent;
}

l
.verify-code .layui-input-append {
  background: red;
}

</style>
