from openai import OpenAI

# Step 1: The "Sensitive" Patient Note
# This note contains real names and dates of birth (PII).
raw_note = """
Patient: Pamela Manasseh, DOB: 15/12/1988. 
Address: 22 Baker Street, London. 
Pamela presented today with a severe headache and dizziness. 
She has a history of migraines and is currently taking Sumatriptan.
"""

# Step 2: The "Anonymizer" Prompt
# We tell the AI to "scrub" the personal data.
system_prompt = """
You are an NHS Information Governance Officer. 
Rewrite the following clinical note to remove all Personally Identifiable Information (PII). 
Replace names with [NAME], dates with [DATE], and addresses with [ADDRESS]. 
Keep all the clinical information (symptoms and medications) exactly as they are.
"""

# Step 3: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal first!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Clinical Note: {raw_note}"}
    ],
    temperature=0.0 # We want absolute accuracy in scrubbing data
)

# Step 4: Print the "Safe" Note
print("--- NHS SAFE CLINICAL NOTE (ANONYMIZED) ---")
print(response.choices[0].message.content)
