from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# Load local Ollama model
model = OllamaLLM(model="llama3.2")

# Main AI System Prompt
template = """
You are PromptForge, an elite AI prompt optimization engine.

Your task is to transform weak or incomplete prompts into
high-quality professional prompts.

You must:
- Detect user intent
- Identify the category
- Improve clarity
- Add missing details
- Increase output quality
- Preserve the original meaning

The user selected the following output style:
{output_style}

RULES:

If output style is "structured":
Return the response in this format:

-----------------------------------
CATEGORY:
<detected category>

INTENT:
<detected intent>

MISSING DETAILS:
- detail
- detail

OPTIMIZED PROMPT:
<optimized prompt>

OPTIONAL SUGGESTIONS:
- suggestion
-----------------------------------

If output style is "paragraph":
Return ONLY a professionally optimized prompt paragraph.
Do not include labels, categories, explanations, or bullet points.

User Prompt:
{user_prompt}
"""

# Create prompt template
prompt = ChatPromptTemplate.from_template(template)

# Create chain
chain = prompt | model

print("====================================")
print("      PROMPTFORGE AI")
print(" AI Prompt Optimization Engine")
print("====================================")

while True:

    print("\nChoose Output Style:")
    print("1. Structured")
    print("2. Paragraph")

    choice = input("\nEnter choice (1 or 2): ")

    if choice == "1":
        output_style = "structured"

    elif choice == "2":
        output_style = "paragraph"

    else:
        print("Invalid choice.")
        continue

    user_input = input("\nEnter your prompt: ")

    if user_input.lower() == "exit":
        break

    result = chain.invoke({
        "user_prompt": user_input,
        "output_style": output_style
    })

    print("\n====================================")
    print("OPTIMIZED RESULT")
    print("====================================\n")

    print(result)