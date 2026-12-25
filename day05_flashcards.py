from studybuddy.chains import make_flashcards

result = make_flashcards("Prompt Templates")

print("\n--- FLASHCARDS ---")

for card in result.cards:
    print("Q:", card.question)
    print("A:", card.answer)
    print()