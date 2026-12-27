from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from pydantic import ValidationError

from app.llm import get_llm

from app.tools.diagnostics import (
    check_vpn_status,
    get_device_information,
    get_user_status
)



TOOLS = [
    check_vpn_status,
    get_device_information,
    get_user_status
]

TOOLS_BY_NAME = {
    tool.name: tool
    for tool in TOOLS
}

MAX_ITERATIONS = 5
MAX_TOOL_CALLS = 8

SYSTEM_PROMPT = """
You are ResolveAI's enterprise IT diagnostic agent.

Your objective is to investigate employee IT incidents
using the available diagnostic tools.

Instructions:

1. Use tools whenever external diagnostic information
   is required.

2. Never invent tool results.

3. Investigate the most relevant information first.

4. Use previous tool observations to determine
   the next diagnostic action.

5. Avoid repeating identical diagnostic checks.

6. If the employee ID is missing, ask for it.

7. Do not perform resolution actions.

8. Stop investigating when sufficient evidence
   is available.

9. If the available tools are insufficient,
   explain what additional information is required.

10. Clearly distinguish confirmed findings
    from suspected root causes.

Return a concise report containing:

- Reported issue
- Diagnostic findings
- Likely root cause
- Recommended next step
"""



def run_diagnostic_agent(
    user_query: str,
    *,
    authorized_employee_id: str
) -> dict:

    llm = get_llm(temperature=0.0)

    llm_with_tools = llm.bind_tools(TOOLS)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_query)
    ]

    tool_call_count = 0

    execution_history = []
    breakpoint()
    for iteration in range(1, MAX_ITERATIONS + 1):

        print(f"\n--- ITERATION {iteration} ---")
        print("current messages:")
        print(messages)

        response = llm_with_tools.invoke(messages)

        messages.append(response)
    
        if response.invalid_tool_calls:
            return {
                "status": "invalid_tool_call",
                "answer": "Unable to process a tool request.",
                "iterations": iteration,
                "tool_calls": tool_call_count,
                "history": execution_history
            }

        if not response.tool_calls:

            return {
                "status": "finished",
                "answer": response.content,
                "iterations": iteration,
                "tool_calls": tool_call_count,
                "history": execution_history
            }

        for tool_call in response.tool_calls:

            if tool_call_count >= MAX_TOOL_CALLS:

                return {
                    "status": "tool_limit_reached",
                    "answer": "Escalate for manual review.",
                    "iterations": iteration,
                    "tool_calls": tool_call_count,
                    "history": execution_history
                }

            tool_name = tool_call["name"]

            tool_args = tool_call["args"]

            print("Selected tool:", tool_name)
            print("Arguments:", tool_args)

            if tool_name not in TOOLS_BY_NAME:

                tool_result = ToolMessage(
                    content="Unknown tool requested.",
                    tool_call_id=tool_call["id"],
                    status="error"
                )

            elif (
                tool_args.get("employee_id")
                != authorized_employee_id
            ):

                tool_result = ToolMessage(
                    content="Employee access denied.",
                    tool_call_id=tool_call["id"],
                    status="error"
                )

            else:

                selected_tool = TOOLS_BY_NAME[tool_name]

                tool_call_count += 1

                try:

                    tool_result = selected_tool.invoke(
                        tool_call
                    )

                except (ValidationError, ValueError):

                    tool_result = ToolMessage(
                        content="Invalid tool arguments.",
                        tool_call_id=tool_call["id"],
                        status="error"
                    )

                except (ConnectionError, TimeoutError):

                    tool_result = ToolMessage(
                        content="Diagnostic service unavailable.",
                        tool_call_id=tool_call["id"],
                        status="error"
                    )

            print("Observation:", tool_result.content)

            messages.append(tool_result)

            execution_history.append({
                "iteration": iteration,
                "tool": tool_name,
                "arguments": tool_args,
                "observation": tool_result.content
            })

    return {
        "status": "iteration_limit_reached",
        "answer": "Investigation incomplete. Escalate.",
        "iterations": MAX_ITERATIONS,
        "tool_calls": tool_call_count,
        "history": execution_history
    }