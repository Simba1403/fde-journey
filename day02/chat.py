from google import genai

client = genai.Client()
previous_id = None  # the model remembers nothing; this id is how we point back to the conversation

while True:
    user_text = input("\nyou> ").strip()
    if user_text in ("", "quit", "exit"):
        break

    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        system_instruction="You help a wealth-management operations team. Keep answers short.",
        input=user_text,
        previous_interaction_id=previous_id,  # None on the first turn
    )
    previous_id = interaction.id

    print("gemini>", interaction.output_text)
    u = interaction.usage
    print(f"[tokens in: {u.total_input_tokens}, out: {u.total_output_tokens}, status: {interaction.status}]")