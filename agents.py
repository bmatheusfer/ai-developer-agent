# criar uma ferramenta para pesquisar documentações 
# criar uma ferramenta para formatar o nosso código
# criar o nosso agente que utilizara essas ferramentas

import os

from scrapper import get_text_from_url
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
    
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

def get_responde_fromopenai(message):

    llm = ChatOpenAI(model_name="gpt-3.5-turbo")

    response = llm.invoke(message)

    return response

@tool
def documentation_tool(url: str, question: str) -> str:
    """ This tool receives as input the URL from the documentation and the question about the documentation that the user wants to be answered """

    context = get_text_from_url(url)

    messages = [
        SystemMessage(content="You're a helpful programming assistant that must explain programming library documentation to users as simples as possible"),
        HumanMessage(content="Documentation: {context} \n\n {question}")
    ]

    response = get_responde_fromopenai(messages)

    return response

@tool
def black_formatter_tool(path: str) -> str:
    """ This tool receives as input a file system path to a python script file and runs black formatter to format the file's python code """

    try:
        os.system(f"poetry run black {path}")
        return "Done!"
    except:
        return "Did not work!"
    
toolkit = [documentation_tool, black_formatter_tool]

llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", """
         You are a programming assistant. Use your tools to answer questions.ChatOpenAi
         If you do not have a tool to answer the question, say so.ChatOpenAi

         Return only answers.
         """),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),        
    ]
)

agent = create_openai_tools_agent(llm, toolkit, prompt)

agent_executor = AgentExecutor(agent=agent, tools=toolkit, verbose=True)

result = agent_executor.invoke(
    {"input": "Quais as métricas padrão que o MLFlow forece para avaliar um modelo de texto baseado na documentação dessa url aqui: https://mlflow.org/docs/latest/llms/llm-evaluate/index.html"}
    )

print(result["output"])