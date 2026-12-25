# Day 5 – Structured Output, Flashcards and Quiz

## What I Learned

Today, I learned about Structured Output using LangChain and Pydantic.

- Learned how to create models using Pydantic BaseModel.
- Understood the use of Field for defining descriptions and validation.
- Learned how to use `with_structured_output()`.
- Understood how LLMs generate structured responses.

## What I Built

### 1. Flashcard Generator
- Created a Flashcard model.
- Created a FlashcardSet model.
- Generated 5 beginner-friendly flashcards about Prompt Templates.

### 2. Quiz Generator
- Created a QuizQuestion model.
- Created a QuizSet model.
- Generated 3 multiple-choice questions.
- Each question contains 4 options.
- Validated the correct answer index between 0 and 3.

### 3. Terminal Quiz
- Displayed questions and options in the terminal.
- Accepted answers from the user.
- Checked correct and incorrect answers.
- Calculated the final score.

## Files Created and Updated

- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `day05_flashcards.py`
- `day05_quiz.py`
- `daily/day05.md`

## What I Observed

Structured output helps generate responses in a predefined format. However, LLM-generated answers can sometimes be incorrect, so checking the generated content is important.

## Conclusion

Today, I learned how to generate structured flashcards and interactive quizzes using LangChain and Pydantic.