import axios from 'axios'

const httpUtil = axios.create({
    timeout: 1000 * 60 * 20,
    baseURL: 'http://127.0.0.1:5000/'
})

httpUtil.interceptors.response.use(response => response.data)

export default httpUtil