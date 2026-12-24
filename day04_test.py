
from studybuddy.chains import study_chain

# Three topics
topics = [
    {"level": "college", "topic": "Tokens"},
    {"level": "college", "topic": "Temperature"},
    {"level": "college", "topic": "Context Window"}
]

# Run all topics using batch()
results = study_chain.batch(topics)

# Print results
for topic, result in zip(topics, results):
    print("\n----------------------------")
    print("TOPIC:", topic["topic"])
    print("----------------------------")
    print(result)
