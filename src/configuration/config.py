from pathlib import Path
import dotenv
import os
dotenv.load_dotenv() # 加载环境变量，通过langsmith来记录每次调用数据
# 数据库配置
MYSQL_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "123456",
    "database": "smart_medical",
    "charset": "utf8mb4",  # 明确指定字符集
    "use_unicode": True,   # 使用Unicode
}

NEO4J_CONFIG = {
    "uri":"neo4j://localhost",
    "auth":("neo4j","Wjw.0219")
}

# 路径配置
ROOT_DIR = Path(__file__).parent.parent.parent
WEB_STATIC_DIR = ROOT_DIR / "src" / "backend" /"templates"
#使用线上模型
EMBEDDING_MODEL_PATH = "BAAI/bge-large-zh-v1.5"
# EMBEDDING_MODEL_PATH = ROOT_DIR / "pretrained" / "bge-base-zh-v1.5"
VECTOR_STORE_DIR = ROOT_DIR / 'data' / 'vectorstore'
# 其他配置
AGENT_WITH_MEMORY = True
AGENT_STREAM_OUTPUT = True

#LLM配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

if __name__ == "__main__":
    print(DEEPSEEK_API_KEY)

