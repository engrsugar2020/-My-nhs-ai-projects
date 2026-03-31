from openai import OpenAI

# Step 1: A "Messy" Clinical Note with lots of PII
# This contains names, phone numbers, emails, and NHS numbers.
raw_note = """
Patient: James Wilson (NHS No: 123 456 7890). 
Contact: james.wilson@email.com, 07700 900123.
James called today regarding his follow-up at St Thomas' Hospital. 
He reported chest pain starting yesterday. 
Please contact him at his mobile number to confirm his appointment on 15/04/2026.
"""

# Step 2: The "Advanced Anonymizer" Prompt
# We add more rules to the AI's "brain" here.
system_prompt = """
You are an NHS Information Governance (IG) Officer. 
Rewrite the following clinical note to remove ALL Personally Identifiable Information (PII). 
Use these specific placeholders:
- Names -> [NAME]
- NHS Numbers -> [NHS_NO]
- Email Addresses -> [EMAIL]
- Phone Numbers -> [PHONE]
- Specific Dates -> [DATE]
- Specific Locations -> [LOCATION]

CRITICAL: Keep all clinical symptoms (e.g., 'chest pain') exactly as they are.
"""

# Step 3: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal first!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Clinical Note: {raw_note}"}
    ],
    temperature=0.0 # Zero creativity for maximum safety
)

# Step 4: Print the "Scrubbed" Note
print("--- NHS ADVANCED PRIVACY REPORT ---")
print(response.choices[0].message.content)
