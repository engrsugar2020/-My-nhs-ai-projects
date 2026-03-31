from openai import OpenAI

# Step 1: Define the raw symptoms (unstructured data)
symptoms = ["shortness of breath", "type 2 diabetes", "persistent cough"]

# Step 2: Create a System Prompt for Medical Coding
# We tell the AI to act as an NHS Clinical Coder.
system_prompt = """
You are an NHS Clinical Coder. 
Map the following symptoms to their corresponding SNOMED CT Concept IDs.
Provide the output in a clear table format with the following columns:
- Symptom
- SNOMED CT Concept ID
- Preferred Term
"""

# Step 3: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal first!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Symptoms: {symptoms}"}
    ],
    temperature=0.0 # We use 0.0 for maximum precision in coding
)

# Step 4: Print the Coded Results
print("--- NHS SNOMED CT CODING REPORT ---")
print(response.choices[0].message.content)
