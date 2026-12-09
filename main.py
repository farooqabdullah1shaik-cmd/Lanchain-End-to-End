from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple words"
)

chain = prompt | model

response = chain.invoke({"topic": "Python"})

print(response.content)