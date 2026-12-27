from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from app.agents.langchain_agent import (
    build_diagnostic_agent
)


agent = build_diagnostic_agent(
    authorized_employee_id="EMP101"
)


result = agent.invoke({
    "messages": [
        HumanMessage(
            content="""
            I am EMP101.

            My VPN stopped working after
            a Windows update.

            Investigate the likely root cause.
            """
        )
    ]
})


print("\nAGENT TYPE")
print(type(agent))


print("\nRESULT TYPE")
print(type(result))


print("\nRESULT KEYS")
print(result.keys())


print("\nTOTAL MESSAGES")
print(len(result["messages"]))

print(agent.get_graph().draw_mermaid())
for index, message in enumerate(result["messages"]):

    print(f"\n--- MESSAGE {index} ---")

    print("Type:", type(message))

    print("Content:", message.content)

    if isinstance(message, AIMessage):

        print("Tool calls:", message.tool_calls)

    if isinstance(message, ToolMessage):

        print("Tool call ID:", message.tool_call_id)


print("\nFINAL ANSWER")

print(result["messages"][-1].content)