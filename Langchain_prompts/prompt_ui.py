from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation",
)


model = ChatHuggingFace(llm = llm)

st.header('Research Tool')

paper_input = st.selectbox("Select Reseach Paper Name", ["Attentions is all you need", "BERT: Pre-training of deep bidirectional transformers", "GPT-3: Language Models are few-shot Learners", "Diffusion Models Beat GAN's on image Synthesis"])

style_input = st.selectbox("Select Explanation style", ["Beginner - Friendly", "Technical", "code-oriented","Mathematical"])

length_input = st.selectbox("Select Explanation Length", ["Short (1-2 paragraph)", "Medium(3-5 paragraphs)", "Long(detailed explanation)"])

template = load_prompt('template.json')

#fill the placeholders
# prompt = template.invoke({
#     'paper_input':paper_input,
#         'style_input':style_input,
#         'length_input':length_input
# })

if st.button("Summarize"):
    chain = template | model
    result = chain.invoke({
    'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
})
    st.write(result.content)