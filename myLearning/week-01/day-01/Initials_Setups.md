# **Day 1 — Python Fundamentals for AI Engineering**

**Phase 1: Foundations | Week 1: Python for AI**

Welcome, Abhi. Let's begin your journey towards becoming a Generative AI Engineer, specializing in Agentic AI and developing AI Product Management skills.

Since you already have programming experience with Java, we'll focus on writing Python professionally and understanding how it applies to real AI systems, rather than spending excessive time on basic programming theory.

## **Day 1 learning objectives**

Day 1 of 84

Estimated study time: 2–2.5 hours

- Understand Python's role in AI engineering.
- Set up your development environment.
- Understand variables, data types and operators.
- Learn strings, type conversion and type hints.
- Connect Python fundamentals to real AI use cases.
- Build a basic AI usage and cost calculator.
- Understand the fundamentals of AI Product Management.

# **1. Why Python is important in AI**

Python is widely used in AI because of its extensive ecosystem of libraries, model integrations and developer tools.

| Technology   | Purpose                          |
| ------------ | -------------------------------- |
| Python       | Core programming language        |
| NumPy        | Numerical computations           |
| Pandas       | Data processing                  |
| Scikit-learn | Machine learning                 |
| PyTorch      | Deep learning and model training |
| Hugging Face | Pretrained models and datasets   |
| LangChain    | LLM application development      |
| LangGraph    | Agent orchestration              |
| FastAPI      | AI backend development           |
| Pydantic     | Structured data validation       |

Consider a production AI application:

**Frontend — React / SwiftUI**

**Python backend — FastAPI**

Receives requests and manages application logic

**LLM**

Generates answers

**RAG**

Retrieves knowledge

**Tools**

Execute actions

Python connects all these components.

An AI engineer doesn't necessarily train models every day. Much of the work involves writing software that integrates models, processes data and manages applications reliably.

# **2. Development environment setup**

Since you're working on a Mac and already use VS Code, let's continue with that environment.

Open your VS Code terminal.

### **Step 1: Verify Python installation**

```bash
python3 --version
```

Python 3.11 or 3.12 is a reasonable starting choice for this course.

### **Step 2: Open the Day 01 folder**

Because this course is already organized as a GitHub repository, open the repository folder in VS Code. In the VS Code terminal, move into the Day 01 folder:

```bash
cd week-01/day-01
```

Run the remaining setup commands from this folder.

### **Step 3: Create a virtual environment**

```bash
python3 -m venv .venv
```

Activate it on macOS:

```bash
source .venv/bin/activate
```

Your terminal should now show `(.venv)`.

**What is a virtual environment?**

It isolates the Python packages installed for one project from those used by other projects, preventing dependency conflicts.

### **Step 4: Create your first Python file**

Create `main.py` inside your `day-01` folder.

```python
print("Hello, AI Engineering!")
```

Execute:

```bash
python main.py
```

Expected output:

```plaintext
Hello, AI Engineering!
```

Your repository structure includes the Day 01 lesson and practice files. The `.venv/` directory is created locally when you follow Step 3 and is ignored by Git, so it will not be uploaded:

```plaintext
ai-engineering-journey/
└── week-01/
    └── day-01/
        ├── .venv/                 # local only; do not upload
        ├── README.md              # this lesson
        ├── practice.py
        ├── exercises/
        └── mini-project/
```

No paid APIs or GPU are required for today's lesson.

# **3. Python fundamentals: Java vs Python**

You already understand Java, so use that knowledge to learn Python faster.

| Concept     | Java                        | Python            |
| ----------- | --------------------------- | ----------------- |
| Variable    | `int age = 21;`             | `age = 21`        |
| String      | `String name = "Abhi";`     | `name = "Abhi"`   |
| Boolean     | `boolean active = true;`    | `active = True`   |
| Null value  | `null`                      | `None`            |
| Print       | `System.out.println(name);` | `print(name)`     |
| Function    | `int add(int a, int b)`     | `def add(a, b):`  |
| Code blocks | Curly braces                | Indentation       |
| Typing      | Statically typed            | Dynamically typed |

Python is dynamically typed, but that does not mean it has no types. Every Python object has a type, and incompatible operations can still cause errors.

## **3.1 Variables**

A variable is a name that refers to a value or object.

```python
model_name = "Gemini"
input_tokens = 1500
output_tokens = 500
temperature = 0.7
is_active = True

print(model_name)
print(input_tokens)
```

These represent values you might encounter in an actual AI application.

### **Naming conventions**

```python
# Recommended
model_name = "GPT"
max_tokens = 2000
response_time = 1.5

# Valid but less readable
mn = "GPT"
mt = 2000
rt = 1.5
```

Python convention uses `snake_case` for variable and function names.

## **3.2 Data types**

int

**Whole numbers**

`1500`

AI use: Number of tokens, API requests, documents

float

**Floating-point numbers**

`0.7`

AI use: Temperature, latency, similarity scores

str

**Text**

`"GPT"`

AI use: Prompts, model names, AI responses

bool

**True or false values**

`True`

AI use: User authentication, approval, task status

list

**Ordered, mutable collection**

`["PDF", "TXT"]`

AI use: Conversation messages, documents, search results

dict

**Key-value mapping**

`{"role": "user"}`

AI use: API requests, JSON responses, agent state

tuple

**Immutable sequence**

`(10, 20)`

AI use: Fixed configuration values

set

**Collection of unique elements**

`{"Python", "AI"}`

AI use: Removing duplicated keywords or skills

NoneType

**Absence of a value**

`None`

AI use: Missing API response or optional data

Let's inspect the type of different variables.

```python
model = "Gemini"
tokens = 1500
temperature = 0.7
success = True

print(type(model))
print(type(tokens))
print(type(temperature))
print(type(success))
```

Output:

```plaintext
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

We will study collections such as lists and dictionaries in detail on Day 3, because they are extensively used in LLM APIs and agent development.

# **4. Strings and prompt engineering**

Strings are one of the most important data types for Generative AI engineers because models receive prompts and frequently return text.

## **4.1 String formatting**

In Python, f-strings allow you to dynamically insert variables into text.

```python
name = "Abhi"
topic = "Agentic AI"

prompt = f"Teach {name} about {topic} with examples."

print(prompt)
```

Output:

```plaintext
Teach Abhi about Agentic AI with examples.
```

### **Real-world AI application**

Imagine building a personalized AI tutor.

```python
student_name = "Abhi"
subject = "Python"
difficulty = "Beginner"
language = "English"

prompt = f"""
You are an expert programming tutor.

Student: {student_name}
Subject: {subject}
Difficulty: {difficulty}
Language: {language}

Explain the topic using practical examples.
Provide three practice questions.
"""

print(prompt)
```

This is your first example of **dynamic prompt construction**.

We haven't connected an AI model yet. We are preparing the instructions that an LLM would receive.

## **4.2 Important string operations**

```python
response = "  Artificial Intelligence  "

print(response.strip())
print(response.lower())
print(response.upper())
print(response.replace("Artificial", "Generative"))
print(len(response))
```

| Method      | Purpose                        | AI application          |
| ----------- | ------------------------------ | ----------------------- |
| `strip()`   | Removes surrounding whitespace | Clean user input        |
| `lower()`   | Converts text to lowercase     | Normalize text          |
| `upper()`   | Converts text to uppercase     | Format identifiers      |
| `replace()` | Replaces text                  | Text preprocessing      |
| `split()`   | Splits text                    | Basic text processing   |
| `join()`    | Combines strings               | Construct model context |
| `len()`     | Returns character count        | Validate input length   |

Important distinction: `len(text)` returns the number of characters in a Python string, **not the number of LLM tokens**.

We will study actual tokenization in Week 4.

# **5. Python operators**

## **5.1 Arithmetic operators**

```python
input_tokens = 1500
output_tokens = 500

total_tokens = input_tokens + output_tokens

print(total_tokens)
```

Output:

```plaintext
2000
```

| Operator | Meaning        | Example   | Result   |
| -------- | -------------- | --------- | -------- |
| `+`      | Addition       | `10 + 3`  | 13       |
| `-`      | Subtraction    | `10 - 3`  | 7        |
| `*`      | Multiplication | `10 * 3`  | 30       |
| `/`      | Division       | `10 / 3`  | 3.333... |
| `//`     | Floor division | `10 // 3` | 3        |
| `%`      | Remainder      | `10 % 3`  | 1        |
| `**`     | Exponentiation | `10 ** 3` | 1000     |

## **5.2 Comparison operators**

Imagine that your AI agent has a maximum budget for token usage.

```python
used_tokens = 2500
max_tokens = 3000

print(used_tokens < max_tokens)
print(used_tokens == max_tokens)
print(used_tokens > max_tokens)
```

Output:

```plaintext
True
False
False
```

## **5.3 Logical operators**

Logical operators are particularly useful when building safety checks for AI agents.

```python
user_authenticated = True
action_approved = False

can_execute = user_authenticated and action_approved

print(can_execute)
```

Output:

```plaintext
False
```

Even though the user is authenticated, the action cannot execute because approval is missing.

This is a simplified example of a **human-in-the-loop approval check**.

## **Interactive AI agent permission simulator**

Change the conditions and observe the decision.

User is authenticated

Sensitive action is approved

user_authenticated = True

action_approved = False

**can_execute**

False

Action blocked

In an actual production agent, permissions must also be enforced by the backend, independently of the model's decisions.

# **6. Type conversion and type hints**

## **6.1 Type conversion**

Python provides functions to convert compatible values between data types.

```python
tokens = "1500"

converted_tokens = int(tokens)

print(converted_tokens + 500)
```

Output:

```plaintext
2000
```

Why does this matter?

When reading user input, CSV files, environment variables or external API data, values may arrive as strings instead of numbers.

```python
temperature = float("0.7")
token_limit = int("2048")
message = str(100)

print(temperature)
print(token_limit)
print(message)
```

Be careful with invalid conversions.

```python
tokens = int("hello")
```

This produces a `ValueError`.

Another common mistake:

```python
print(bool("False"))
```

Output:

```plaintext
True
```

Python considers a non-empty string truthy, regardless of what the string says.

We'll cover proper validation and exception handling on Day 5.

## **6.2 Type hints**

Professional Python projects often use type hints to make code more understandable.

Without type hints:

```python
model_name = "Gemini"
max_tokens = 2000
temperature = 0.7
```

With type hints:

```python
model_name: str = "Gemini"
max_tokens: int = 2000
temperature: float = 0.7
is_active: bool = True
```

Type hints are particularly useful in:

- FastAPI backends.
- Pydantic models.
- Agent tool definitions.
- Large Python codebases.
- API request and response schemas.

However, Python type hints do not automatically enforce types at runtime. Validation tools such as Pydantic handle that separately.

# **7. Understanding tokens through a practical example**

Before learning LLM integration, you should understand the basic idea of tokens.

A token is a unit of text processed by a language model. Depending on the tokenizer, it might represent a word, part of a word, punctuation or another text fragment.

Illustrative tokenization — actual tokens depend on the model.

**Artificial intelligence is transforming software.**

Artificial

&#x20;intelligence

&#x20;is

&#x20;transforming

&#x20;software

.

Text is converted into token IDs before being processed by the model.

**Language model**

Generated output tokens

Two basic concepts:

- **Input tokens:** Instructions, user questions and other context supplied to the model.
- **Output tokens:** Tokens generated by the model in response.

Many commercial APIs charge according to token usage, although pricing methods can vary.

This gives us a useful first mini-project.
---

## Day 01 repository materials

- [Exercises](exercises/exercises.md)
- [Mini-project: Token Usage and Cost Calculator](mini-project/README.md)
- [Python practice examples](practice.py)

**Source note:** The supplied lesson introduces a token-cost mini-project but ends before giving its implementation. The mini-project in this repository is a beginner-friendly starter created to complete that practical step. The learning objectives also mention AI Product Management, but the supplied lesson text does not include a dedicated section on that topic; it has not been invented here.
