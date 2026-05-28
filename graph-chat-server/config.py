from urllib.parse import quote

# 私有配置项（外部不可见）
_URL = "192.168.53.219"
_PORT = 32306
_DB_NAME = "test_dwp"
_USERNAME = "root"
_PASSWORD = "kotei@2022"

# 对密码进行 URL 编码
_ENCODED_PASSWORD = quote(_PASSWORD)

# 构建数据库连接 URL（外部可访问）
DATABASE_URL = f"mysql+pymysql://{_USERNAME}:{_ENCODED_PASSWORD}@{_URL}:{_PORT}/{_DB_NAME}"
