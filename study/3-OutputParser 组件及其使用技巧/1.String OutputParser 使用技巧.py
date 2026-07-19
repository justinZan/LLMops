import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

# 1.编排提示词模板
prompt = ChatPromptTemplate.from_template("{query}")

# 2.构建大语言模型
llm = ChatOpenAI(model="deepseek-chat")

# 3.创建字符输出解析器
parser = StrOutputParser()

# 4.调用大语言模型并解析
content = parser.invoke(llm.invoke(prompt.invoke({"query": "你好 你是？"})))

# 文本输出解释器-- 传入什么返回什么

print(content)
