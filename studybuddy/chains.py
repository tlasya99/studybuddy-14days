
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

# Get the language model
llm = get_llm()

# STEP 1: Explanation chain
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

explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)

# STEP 2: Revision points chain
revision_prompt = ChatPromptTemplate.from_template(
    "Turn the following explanation into exactly "
    "3 short and easy revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)

# STEP 3: Flashcard chain
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Each card should have a question and a one-line answer."
    )

    return result


# STEP 4: Summarisation chain
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following study notes for a beginner. "
    "Use simple language and give 5 important bullet points:\n\n{text}"
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)
