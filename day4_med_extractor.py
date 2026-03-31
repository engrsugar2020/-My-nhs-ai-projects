from openai import OpenAI

# Step 1: The "Messy" Clinical Note
# This contains multiple medications hidden in a paragraph.
clinical_note = """
Patient was advised to continue taking Amoxicillin 500mg three times a day for his chest infection. 
He should also take Paracetamol 1g every 4 to 6 hours as needed for pain. 
His regular Atorvastatin 20mg at night should be continued. 
Please ensure he takes the Amoxicillin orally.
"""

# Step 2: The "Pharmacist" Prompt
# We tell the AI to extract data into a specific structure (JSON format).
system_prompt = """
You are an NHS Clinical Pharmacist. 
Extract all medications from the provided clinical note. 
For each medication, identify:
- Drug Name
- Dosage (e.g., 500mg)
- Frequency (e.g., three times a day)
- Route (e.g., Oral)

Provide the output as a structured list.
"""

# Step 3: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal first!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Clinical Note: {clinical_note}"}
    ],
    temperature=0.0 # Zero creativity for clinical safety
)

# Step 4: Print the Structured Med List
print("--- NHS STRUCTURED MEDICATION LIST ---")
print(response.choices[0].message.content)
