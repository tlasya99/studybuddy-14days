
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm

# Get the language model
llm = get_llm()

# STEP 1: Explanation prompt template
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain topics to a {level} learner "
        "in simple language under 120 words."
    ),
    (
        "human",
        "Explain {topic}."
    ),
])

# Create explain_chain
explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)

# STEP 2: Revision points prompt template
revision_prompt = ChatPromptTemplate.from_template(
    "Turn the following explanation into exactly "
    "3 short and easy revision bullet points:\n\n{text}"
)

# Create study_chain
study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)