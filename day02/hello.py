from google import genai

client = genai.Client()  # reads your key from the GEMINI_API_KEY environment variable

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="In two sentences: what does a mutual fund's NAV mean?",
)

print(interaction.output_text)
print("---")
print("status:        ", interaction.status)  # "completed", or "incomplete" if it ran out of room
print("input tokens:  ", interaction.usage.total_input_tokens)
print("output tokens: ", interaction.usage.total_output_tokens)
print("thought tokens:", interaction.usage.total_thought_tokens)
print("interaction id:", interaction.id)