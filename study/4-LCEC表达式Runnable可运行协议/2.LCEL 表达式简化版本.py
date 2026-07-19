import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

# 1.构建组件
prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatOpenAI(model="deepseek-chat")
parser = StrOutputParser()

# 2.定义一个链
chain = prompt | llm | parser

# 3.调用链得到结果
print(chain.invoke({"query": "请将一个公务员的冷笑话"}))
