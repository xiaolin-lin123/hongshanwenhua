## 安装依赖

```shell
 pip install pandas flask flask_cors py2neo flask_sqlalchemy PyJWT openai
```

### **启动流程**
1. 初始化数据库：
   ```bash
   py data_process.py
   ```
2. 启动服务：
   ```bash
   py app.py
   ```