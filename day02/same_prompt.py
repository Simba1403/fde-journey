import time

from google import genai

client = genai.Client()


def ask(prompt: str) -> str:
    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input=prompt,
        generation_config={"thinking_level": "low"},
    )
    time.sleep(6)  # free tier allows only a few requests per minute
    return (interaction.output_text or "").strip()


OPEN = "Suggest one name for an app that tracks mutual fund SIPs. Reply with the name only."

CLOSED = """A SIP auto-debit failed. The bank's response file says: "DR A/C BAL INSUFF".
Pick exactly one label: INSUFFICIENT_FUNDS, ACCOUNT_CLOSED, SIGNATURE_MISMATCH, OTHER.
Reply with the label only."""

for name, prompt in [("Open question", OPEN), ("Closed question", CLOSED)]:
    print(f"\n{name}:")
    for run in range(1, 6):
        print(f"  run {run}: {ask(prompt)}")