from openai import OpenAI

# Step 1: Define a "Structured" Patient Record
# In healthcare, we use dictionaries to keep data organized.
patient_record = {
    "name": "John Doe",
    "age": 72,
    "symptoms": ["shortness of breath", "persistent cough", "mild fever"],
    "history": "Type 2 Diabetes, Hypertension",
    "current_meds": "Metformin, Lisinopril"
}

# Step 2: Create a System Prompt for the NHS
# We tell the AI to act like a professional NHS Clinician.
system_prompt = "You are an NHS Senior Registrar. Summarize the patient data into a professional clinical handover."

# Step 3: Format the User Prompt
# We turn our dictionary into a string so the AI can read it.
user_prompt = f"Patient Record: {patient_record}"

# Step 4: Call the API
client = OpenAI() # Remember to 'export' your key in the terminal first!

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ],
    temperature=0.2 # We keep temperature low for medical accuracy
)

# Step 5: Print the Professional Summary
print("--- NHS CLINICAL HANDOVER ---")
print(response.choices[0].message.content)