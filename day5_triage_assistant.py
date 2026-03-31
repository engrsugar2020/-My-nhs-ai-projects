from openai import OpenAI

# Step 1: Three different patient messages
# One is an emergency, one is urgent, one is routine.
patient_queries = [
    "I have a very bad cough and a runny nose for 2 days. No fever.",
    "I have sudden chest pain that spreads to my left arm and I feel sweaty.",
    "My back has been aching for 3 weeks after I moved some furniture."
    "I crave for some pepper soup"
]

# Step 2: The "Triage Nurse" Prompt
# We define the "Urgency Levels" used in the NHS.
system_prompt = """
You are an NHS Triage Nurse. 
Analyze the patient's query and categorize it into one of these levels:
1. [EMERGENCY] - Life-threatening. Call 999 immediately.
2. [URGENT] - Needs to be seen within 24 hours (NHS 111).
3. [ROUTINE] - Can wait for a GP appointment (3-7 days).
4. [URGENT] - Patient needs some pepper soup immediately.


For each query, you MUST:
- State the Category.
- Identify any 'Red Flags' (danger signs).
- Give a brief 'Next Step' instruction.
"""

# Step 3: Call the API
client = OpenAI() # Remember: 'export' your key in the terminal!

# We will loop through each query to triage them one by one
print("--- NHS CLINICAL TRIAGE REPORT ---")
for query in patient_queries:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Patient Query: {query}"}
        ],
        temperature=0.0
    )
    
    print(f"\nPatient said: '{query}'")
    print(response.choices[0].message.content)
    print("-" * 30)
