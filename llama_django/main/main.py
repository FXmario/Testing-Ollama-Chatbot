from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model="alkindivv/Llama-3.2-1B-Indo")

template = """
You're an expert in answering some question about a pizza restaurant:

Here are some relevant reviews: {reviews}

Here is the question to answer: {question}
"""

prompts = ChatPromptTemplate.from_template(template)

chain = prompts | model

result = chain.invoke({"reviews": [], "question": "What is the best pizza place in the town?"})
print(result)
