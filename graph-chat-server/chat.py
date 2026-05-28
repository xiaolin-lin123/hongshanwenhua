import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from py2neo import Graph
# LangChain 核心导入
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

# 加载环境变量（建议把密钥放在 .env 文件中，避免硬编码）
load_dotenv()

# 配置项（建议从环境变量读取，更安全）
APIKEY = os.getenv("ARK_API_KEY", "3104f9c8-2068-4f3a-8cd4-f64b6f0fe8d5")
MODEL = os.getenv("ARK_MODEL", "doubao-1-5-pro-32k-250115")
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "010206")

# 初始化 OpenAI 客户端（兼容火山方舟）
openai_client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key=APIKEY
)

# 初始化 LangChain 的 LLM 实例（核心改造点）
llm = ChatOpenAI(
    model=MODEL,
    temperature=0.1,
    api_key=APIKEY,
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    max_tokens=5000
)


class ChatHandler:
    def __init__(self):
        # ========== 核心改造：使用 LangChain PromptTemplate 管理提示词 ==========
        # 1. 实体识别提示词模板（带 JSON 解析器）
        self.entity_recognition_prompt = PromptTemplate(
            template="""
你是一个实体识别专家，请完成以下任务：
【指令】
1. 分析用户问题，识别其中包含的关键实体
2. 实体通常是指具体的名称、事物、概念等
3. 以JSON格式返回识别结果，键为"entities"，值为实体列表
4. 如果没有识别到实体，返回空列表
5.类似"第二地点四号冢垫土层"是一条实体，不要拆分

【问题】
{question}
""",
            input_variables=["question"],
        )

        # 2. 回答问题的提示词模板
        self.answer_prompt = PromptTemplate(
            template="""
你是一个红山文化考古专家，请完成以下任务：
【指令】
1. 如果查询到知识图谱信息，优先严格基于知识图谱信息回答
2. 如果没有查询到知识图谱信息，请根据您的自身知识储备，准确专业回答用户提问
3. 回答需简洁专业，不要编造，避免主观臆断

【已知信息】
{context}

【问题】
{question}
""",
            input_variables=["context", "question"],
        )

        # 初始化 JSON 解析器（LangChain 内置，替代手动 json.loads）
        self.json_parser = JsonOutputParser()

    def connect_to_graph(self):
        """连接 Neo4j 知识图谱"""
        try:
            graph = Graph(
                NEO4J_URI,
                auth=(NEO4J_USER, NEO4J_PASSWORD)
            )
            # 测试连接
            graph.run("MATCH (n) RETURN count(n) as count").data()
            print("知识图谱连接成功")
            return graph
        except Exception as e:
            print(f"知识图谱连接失败: {e}")
            raise

    def recognize_entities(self, question):
        """使用 LangChain + LLM 识别实体（核心改造）"""
        try:
            # 1. 组装提示词（LangChain 自动替换变量）
            prompt = self.entity_recognition_prompt.format(question=question)

            # 2. 调用 LLM（LangChain 封装，简化调用逻辑）
            response = llm.invoke(prompt)

            # 3. 解析 JSON 结果（LangChain 内置解析器，更健壮）
            entities_data = self.json_parser.parse(response.content)
            return entities_data.get('entities', [])

        except OutputParserException as e:
            print(f"实体识别结果解析失败（非标准JSON）: {e}")
            return []
        except Exception as e:
            print(f"实体识别出错: {e}")
            return []

    def query_knowledge_graph(self, graph, entities):
        """根据实体查询知识图谱（逻辑不变，增加容错）"""
        if not entities:
            return []

        # 构造 Cypher 查询条件
        entity_conditions = []
        for i, entity in enumerate(entities):
            escaped_entity = entity.replace("'", "\\'")
            entity_conditions.append(f"n.name CONTAINS '{escaped_entity}' OR '{escaped_entity}' CONTAINS n.name")

        where_clause = " OR ".join(entity_conditions)
        query_string = f"""
        MATCH (n)
        WHERE {where_clause}
        MATCH p=(n)-[r*1]-(m)
        RETURN p
        """

        try:
            results = graph.run(query_string).data()
            print(f"知识图谱查询到 {len(results)} 条结果")
            return results
        except Exception as e:
            print(f"Cypher查询出错: {e}")
            return []

    def format_results(self, results):
        """格式化知识图谱查询结果（逻辑不变）"""
        sentences = []
        if not results:
            return ["未查询到相关信息"]

        for result in results:
            path = result['p']
            nodes = path.nodes
            relationships = path.relationships

            for i in range(len(relationships)):
                start_node = nodes[i]
                end_node = nodes[i + 1]
                relationship = relationships[i]

                # 处理起始节点属性
                start_attrs = ', '.join(
                    f"{key}={value}" for key, value in start_node.items()
                    if key not in ['name', 'id']
                )
                start_sent = f"{start_node['name']}"
                if start_attrs:
                    start_sent += f"（{start_attrs}）"

                # 处理结束节点属性
                end_attrs = ', '.join(
                    f"{key}={value}" for key, value in end_node.items()
                    if key not in ['name', 'id']
                )
                end_sent = f"{end_node['name']}"
                if end_attrs:
                    end_sent += f"（{end_attrs}）"

                sentence = f"{start_sent} 通过【{relationship.__class__.__name__}】关联到 {end_sent}"
                sentences.append(sentence)

        return sentences

    def generate_answer(self, question, context):
        """使用 LangChain 生成最终回答（核心改造）"""
        try:
            # 1. 组装回答提示词
            prompt = self.answer_prompt.format(context=context, question=question)

            # 2. 调用 LLM 生成回答
            response = llm.invoke(prompt)

            return {
                "content": response.content,
                "role": "assistant"
            }
        except Exception as e:
            print(f"回答生成出错: {e}")
            return {
                "content": "抱歉，生成回答时出现错误，请稍后重试",
                "role": "assistant"
            }

    def chat(self, question):
        """主对话流程（逻辑优化）"""
        print(f"用户问题: {question}")

        # 1. 识别实体
        entities = self.recognize_entities(question)
        print(f"识别到的实体: {entities}")

        # 2. 连接知识图谱并查询
        graph = self.connect_to_graph()
        results = self.query_knowledge_graph(graph, entities)

        # 3. 格式化查询结果
        sentences = self.format_results(results)
        context = "\n".join(sentences[:200])
        print(f"构建的上下文: {context[:200]}...")  # 只打印前200字符

        # 4. 生成回答
        return self.generate_answer(question, context)


# 测试代码
if __name__ == "__main__":
    handler = ChatHandler()
    # 测试问题
    test_question = "第二地点四号冢垫土层有哪些关联信息？"
    answer = handler.chat(test_question)
    print("\n最终回答:")
    print(answer["content"])