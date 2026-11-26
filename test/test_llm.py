import os

from accelerate.commands.merge import description
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from pydantic import BaseModel, Field

load_dotenv()
llm=init_chat_model(
    model=os.getenv("LLM_DEFAULT_MODEL"),
    model_provider="openai",
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)

class course(BaseModel):
    title: str =Field(description="课程标题")
    time: str =Field(description="课程时长")

parse=JsonOutputParser(pydantic_object=course)
prompt=ChatPromptTemplate.from_messages([("system","你是一个课程信息提取工具,{format_instructions}"),("human","{text}")])
prompt = prompt.partial(format_instructions=parse.get_format_instructions())

chain=prompt|llm|parse
result=chain.invoke({"text":"我上了一节标题为音你心动为主题的音乐课，一共2个小时"})
print(result)