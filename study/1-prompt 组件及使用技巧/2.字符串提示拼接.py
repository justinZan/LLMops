from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template("请讲一个关于{subject}的笑话") + "让我开心一下" + "\n使用{language}语言"

print(prompt.invoke({"subject": "公务员", "language": "英语"}).to_string())
