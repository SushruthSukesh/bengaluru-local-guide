from kiro import Agent

agent = Agent(
    context_path="./.kiro/product.md"
)

print("🍽️ Bengaluru Street Food Guide (Ask like a local!)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Kiro: Scene illa machaa, catch you later 👋")
        break
    response = agent.run(user_input)
    print(f"Kiro: {response}\n")
