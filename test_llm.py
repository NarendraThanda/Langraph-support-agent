import llm

response = llm.invoke(
    "Explain langraph in simple words"
)

print(response.content)