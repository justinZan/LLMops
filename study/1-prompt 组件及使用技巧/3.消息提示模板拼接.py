from langchain_core.prompts import ChatPromptTemplate

system_chart_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是OpenAI 开发的聊天机器人，请根据用户提问进行回复，我叫{username}")
])

human_chart_prompt = ChatPromptTemplate.from_messages([
    ("human", "{query}")
])

chart_prompt = system_chart_prompt + human_chart_prompt

print(chart_prompt.invoke({
    "username": "丁帅帅",
    "query": "你好，你是?"
}))
# messages=[SystemMessage(content='你是OpenAI 开发的聊天机器人，请根据用户提问进行回复，我叫丁帅帅', additional_kwargs={}, response_metadata={}), HumanMessage(content='你好，你是?', additional_kwargs={}, response_metadata={})]

print(chart_prompt.invoke({
    "username": "丁帅帅",
    "query": "你好，你是?"
}).to_string())
# System: 你是OpenAI 开发的聊天机器人，请根据用户提问进行回复，我叫丁帅帅
# Human: 你好，你是?
