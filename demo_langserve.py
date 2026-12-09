from fastapi import FastAPI
import uvicorn

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes

# Load environment variables
load_dotenv()

# 1. Create prompt template
system_template = "Translate the following into {language}:"

prompt_template = ChatPromptTemplate.from_messages([
    ('system', system_template),
    ('user', '{text}')
])

# 2. Create Groq model
model = ChatGroq(model="openai/gpt-oss-20b")

# 3. Create parser
parser = StrOutputParser()

# 4. Create chain
chain = prompt_template | model | parser

# 5. Create FastAPI application
app = FastAPI(
    title="My LLM API",
    description="My first LLM API using Groq",
    version="1.0",
)

# 6. Add LangServe route
add_routes(
    app,
    chain,
    path="/chain"
)

# 7. Run server
if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)