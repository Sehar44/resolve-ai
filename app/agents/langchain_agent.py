



from langchain.agents import create_agent
from langchain_core.messages import ToolMessage

from app.agents.diagnostic_agent_manual import SYSTEM_PROMPT, TOOLS
from app.llm import get_llm
from langchain.agents.middleware import (
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
    wrap_tool_call,
)


ModelCallLimitMiddleware(run_limit=5)
ToolCallLimitMiddleware(run_limit=5)


def build_diagnostic_agent(authorized_employee_id: str):
    llm=get_llm(temperature=0.0)
    agent = create_agent(
        model=llm,
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        middleware = [
            ModelCallLimitMiddleware(run_limit=5),
            ToolCallLimitMiddleware(run_limit=5),
            employee_access_middleware(authorized_employee_id)
        ]
    )
    return agent


def employee_access_middleware(authorized_employee_id):

    @wrap_tool_call
    def validate_employee(request, handler):

        tool_call = request.tool_call
        employee_id = tool_call["args"].get("employee_id")
        if employee_id != authorized_employee_id:
            return ToolMessage(
                content="Employee access denied",
                tool_call_id=tool_call["id"],
                status="error"
            )
        return handler(request) #It is the callable that continues the tool execution process.
    return validate_employee