import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()


def retrieval(query: str) -> str:
    print("正在检索：", query)
    return "我是慕小课"


# 1.编排prompt
prompt = ChatPromptTemplate.from_template("""请根据用户的问题回答，可以参考对应的上下文进行生成。


<context>
{context}
<context>

用户的提问是：{query}
""")

# 2.创建大语言模型
llm = ChatOpenAI(model="deepseek-chat")

# 3.输出解析器
parser = StrOutputParser()

# 4.构建链
# chain = {
#             "context": retrieval,
#             "query": RunnablePassthrough(),
#         } | prompt | llm | parser

chain = RunnablePassthrough.assign(context=lambda x: retrieval(x["query"])) | prompt | llm | parser

# 5.调用链
content = chain.invoke({"query": "你好，我是谁？"})

print(content)
