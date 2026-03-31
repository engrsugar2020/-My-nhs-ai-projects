from openai import OpenAI

# Step 1: The "High-Risk" Reference List
# These are real high-risk drugs in the NHS (often called 'RED' drugs).
# Step 1: Expanded High-Risk Reference List (NHS Red/Amber Drugs)
high_risk_drugs = [
    "Warfarin", "Rivaroxaban", "Apixaban",    # Anticoagulants (Blood thinners)
    "Methotrexate", "Azathioprine",           # Immunosuppressants
    "Lithium", "Clozapine",                   # Mental Health (High monitoring)
    "Digoxin", "Amiodarone",                  # Heart Rhythm
    "Insulin", "Gliclazide",                  # Diabetes (Hypoglycemia risk)
    "Phenytoin", "Sodium Valproate"           # Antiepileptics
]


# Step 2: The Patient's Clinical Note
# We added 'Warfarin' here to see if the AI catches it!
# Step 2: The Patient's Clinical Note
# Let's test if it catches 'Apixaban' and 'Methotrexate'
clinical_note = """
Patient is a 68-year-old male prescribed Apixaban 5mg BD for stroke prevention. 
He also takes Methotrexate 15mg once weekly for rheumatoid arthritis. 
He uses Paracetamol for pain as required.
"""


# Step 3: The "Safety Officer" Prompt
# We give the AI the 'High-Risk' list and ask it to flag any matches.
system_prompt = f"""
You are an NHS Clinical Safety Officer. 
Compare the patient's medications against this High-Risk Drug List: {high_risk_drugs}.

If a medication is on the High-Risk list, you MUST:
1. Flag it as [HIGH RISK].
2. Provide a brief safety warning for the clinician.
3. Suggest a required monitoring action (e.g., blood tests).

If it is not on the list, mark it as [LOW RISK].
"""

# Step 4: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Patient Note: {clinical_note}"}
    ],
    temperature=0.0 # Absolute precision for safety
)

# Step 5: Print the Safety Report
print("--- NHS CLINICAL SAFETY CHECK REPORT ---")
print(response.choices[0].message.content)
