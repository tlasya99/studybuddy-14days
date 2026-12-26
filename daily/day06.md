
# Day 6 - Chat History and Memory

## Objective
To build a terminal chatbot that remembers previous conversations using LangChain.

## What I implemented
1. Created chat.py.
2. Added a friendly StudyBuddy system persona.
3. Used SystemMessage and HumanMessage.
4. Stored user and AI messages in conversation history.
5. Implemented history trimming.

## Experiment 1: Before Trimming
StudyBuddy remembered my name and exam date because the complete conversation history was available.

## Experiment 2: After Trimming
I kept only the system message and the last four messages.

StudyBuddy started forgetting older information because previous messages were removed.

## Observation
Without trimming, the chatbot can use earlier messages.
After trimming, it may forget information that is no longer present in the conversation history.

## Conclusion
I successfully implemented a terminal-based chatbot with conversation history and understood how trimming affects LLM memory.
