from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template = 'Generate 5 intresting facts about {topic}',
    input_variables=['topic']
)

model = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation",
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic':'football'})

# print(result)

chain.get_graph().print_ascii()