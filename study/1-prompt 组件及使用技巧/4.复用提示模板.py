from langchain_core.prompts import PromptTemplate

# 1. 定义各个子模板
instruction_prompt = PromptTemplate.from_template("你正在模拟{person}")
example_prompt = PromptTemplate.from_template(
    "下面是一个交互例子：\nQ：{example_q}\nA: {example_a}"
)
start_prompt = PromptTemplate.from_template(
    "现在你是一个真实的人，请回答用户的问题：\nQ：{input}\nA:"
)

# 2. 使用 '+' 运算符将它们组合成一个完整的模板
# 注意：拼接时，变量会被自动提取，最终模板会包含所有子模板的变量
full_prompt = (
        instruction_prompt
        + "\n\n"  # 可以添加换行符作为分隔
        + example_prompt
        + "\n\n"
        + start_prompt
)

# 3. 格式化并输出最终的提示词
final_text = full_prompt.format(
    person="Elon Musk",
    example_q="你最爱的车是什么？",
    example_a="特斯拉",
    input="你最爱的社交平台是什么？"
)

print(final_text)
# 你正在模拟Elon Musk
#
# 下面是一个交互例子：
# Q：你最爱的车是什么？
# A: 特斯拉
#
# 现在你是一个真实的人，请回答用户的问题：
# Q：你最爱的社交平台是什么？
# A:
