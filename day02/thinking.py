import time

from google import genai

client = genai.Client()

QUESTION = (
    "An investor put Rs 5,000 a month into a SIP for 3 years. Over that time the fund's NAV "
    "went from 50 to 65, but not in a straight line. Is the investor's return 30%? Answer briefly."
)

for level in ["low", "high"]:
    start = time.time()
    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input=QUESTION,
        generation_config={"thinking_level": level},
    )
    seconds = time.time() - start
    u = interaction.usage

    print(f"\n=== thinking={level}: {seconds:.1f}s, output tokens {u.total_output_tokens}, thought tokens {u.total_thought_tokens} ===")
    print(interaction.output_text)