"""Day 01 practice: Python fundamentals for AI engineering.

Run from this directory with:
    python practice.py
"""

print("=== 1. Variables and data types ===")
model_name: str = "Gemini"
input_tokens: int = 1500
output_tokens: int = 500
temperature: float = 0.7
is_active: bool = True

print(model_name)
print(input_tokens)
print(type(model_name))
print(type(input_tokens))
print(type(temperature))
print(type(is_active))

print("\n=== 2. A few more Python data types ===")
file_types = ["PDF", "TXT"]
request = {"role": "user", "content": "Explain Python variables."}
fixed_limits = (1024, 2048)
unique_skills = {"Python", "AI", "Python"}
optional_response = None

print(file_types)
print(request)
print(fixed_limits)
print(unique_skills)
print(optional_response)

print("\n=== 3. Build a prompt with an f-string ===")
student_name = "Abhi"
topic = "Agentic AI"
difficulty = "Beginner"
prompt = f"Teach {student_name} about {topic} at a {difficulty} level, with examples."
print(prompt)

print("\n=== 4. String operations ===")
response = "  Artificial Intelligence  "
print(response.strip())
print(response.lower())
print(response.upper())
print(response.replace("Artificial", "Generative"))
print(len(response))  # Character count, not LLM token count.

print("\n=== 5. Operators ===")
total_tokens = input_tokens + output_tokens
print("Total tokens:", total_tokens)
print("Used tokens below limit:", total_tokens < 3000)

user_authenticated = True
action_approved = False
can_execute = user_authenticated and action_approved
print("Agent action allowed:", can_execute)

print("\n=== 6. Type conversion ===")
tokens_from_text = "1500"
converted_tokens = int(tokens_from_text)
temperature_from_text = float("0.7")
print(converted_tokens + 500)
print(temperature_from_text)
print(str(100))

print("\nDay 01 practice completed.")
