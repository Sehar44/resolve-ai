

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from app.agents.knowledge_agent import build_knowledge_agent


agent = build_knowledge_agent()

user_query = input("Please enter your query")
messages = [
     HumanMessage(content=user_query)
]

result = agent.invoke(
    {
        "messages":messages
    }
)

for index, message in enumerate(
    result["messages"]
):

    print(f"\n--- MESSAGE {index} ---")

    print("TYPE:", type(message).__name__)

    if isinstance(message, AIMessage):

        print("TOOL CALLS:", message.tool_calls)

    if isinstance(message, ToolMessage):

        print("OBSERVATION:", message.content)


print("\nFINAL ANSWER:")

print(result["messages"][-1].content)

print(result['messages'][-1].content)