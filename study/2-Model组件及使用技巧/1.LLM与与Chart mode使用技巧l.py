from datetime import datetime

import dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

# 1.编排prompt

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是OpenAI开发的聊天机器人,请回答用户的问题，现在的时间是{now}"),
    ("human", "{query}")
]).partial(now=datetime.now())

# 创建大语言模型
llm = ChatOpenAI(model="deepseek-chat")

ai_message = llm.invoke(prompt.invoke({"query": "现在是几点，请将一个关于程序员的冷笑话"}))
# prompt.invoke 产生promote value

print(ai_message)
# content='现在是2026年7月15日23:09（晚上11点09分）。\n\n关于程序员的冷笑话：  \n**为什么程序员分不清万圣节和圣诞节？**  \n因为 Oct 31 和 Dec 25 在程序员眼里都是“八进制31等于十进制25”……（笑点：八进制31 = 3×8+1=25，正好等于十进制的12月25日）' additional_kwargs={'refusal': None} response_metadata={'token_usage': {'completion_tokens': 88, 'prompt_tokens': 44, 'total_tokens': 132, 'completion_tokens_details': None, 'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 0}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 44}, 'model_provider': 'openai', 'model_name': 'deepseek-v4-flash', 'system_fingerprint': 'fp_8b330d02d0_prod0820_fp8_kvcache_20260402', 'id': '01f6dff3-6230-468f-8784-52870f68ba13', 'finish_reason': 'stop', 'logprobs': None} id='lc_run--019f6653-9db5-71a3-b348-e3d742c877e9-0' tool_calls=[] invalid_tool_calls=[] usage_metadata={'input_tokens': 44, 'output_tokens': 88, 'total_tokens': 132, 'input_token_details': {'cache_read': 0}, 'output_token_details': {}}

print(ai_message.content)
# 现在是2026年7月15日23:09（晚上11点09分）。
#
# 关于程序员的冷笑话：
# **为什么程序员分不清万圣节和圣诞节？**
# 因为 Oct 31 和 Dec 25 在程序员眼里都是“八进制31等于十进制25”……（笑点：八进制31 = 3×8+1=25，正好等于十进制的12月25日）

print(ai_message.response_metadata)
# {'token_usage': {'completion_tokens': 88, 'prompt_tokens': 44, 'total_tokens': 132, 'completion_tokens_details': None, 'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 0}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 44}, 'model_provider': 'openai', 'model_name': 'deepseek-v4-flash', 'system_fingerprint': 'fp_8b330d02d0_prod0820_fp8_kvcache_20260402', 'id': '01f6dff3-6230-468f-8784-52870f68ba13', 'finish_reason': 'stop', 'logprobs': None}
