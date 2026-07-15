import datetime

from langchain_core.messages import AIMessage
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, HumanMessagePromptTemplate, MessagesPlaceholder

prompt = PromptTemplate.from_template("请讲一个关于{subject}的笑话")

print(prompt.format(subject="程序员"))
# Format 固定返回的是文本
# 请讲一个关于程序员的笑话

prompt_value = prompt.invoke({"subject": "公务员"})
# invoke 转换成提示值，提示值可以转换成String，又可以转换成消息
print(prompt_value.to_string())
# 请讲一个关于公务员的笑话
print(prompt_value.to_messages())
# [HumanMessage(content='请讲一个关于公务员的笑话', additional_kwargs={}, response_metadata={})]

chart_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是OpenAI 开发的聊天机器人，请根据用户的提问进行回复，当前的时间为：{now}"),
    MessagesPlaceholder("chart_history"),  # 有时候还有其他的消息，但是不确定
    HumanMessagePromptTemplate.from_template("请讲一个关于{subject}的冷笑话")
]).partial(now=datetime.datetime.now().strftime("%Y-%m-%d- %H:%M:%S"))

chart_prompt_value = chart_prompt.invoke({
    # "now": datetime.datetime.now(),
    "chart_history": [("human", "我是丁帅帅"),
                      AIMessage("你好，我是ChartGPT，有什么可以帮到您的吗")],
    "subject": "老师"
})
print(chart_prompt_value)
# messages=[SystemMessage(content='你是OpenAI 开发的聊天机器人，请根据用户的提问进行回复，当前的时间为：2026-07-15- 22:17:46', additional_kwargs={}, response_metadata={}), HumanMessage(content='我是丁帅帅', additional_kwargs={}, response_metadata={}), AIMessage(content='你好，我是ChartGPT，有什么可以帮到您的吗', additional_kwargs={}, response_metadata={}, tool_calls=[], invalid_tool_calls=[]), HumanMessage(content='请讲一个关于老师的冷笑话', additional_kwargs={}, response_metadata={})]


print(chart_prompt_value.to_string())
# System: 你是OpenAI 开发的聊天机器人，请根据用户的提问进行回复，当前的时间为：2026-07-15- 22:07:50
# Human: 我是丁帅帅
# AI: 你好，我是ChartGPT，有什么可以帮到您的吗
# Human: 请讲一个关于老师的冷笑话
