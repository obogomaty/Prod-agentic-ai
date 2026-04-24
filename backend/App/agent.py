from groq import Groq
from .config import GROQ_API_KEY
# from .tools import safe_math
from .tools import smart_math_solver
from .guardrails import is_safe_input
from .tracer import trace

client = Groq(api_key=GROQ_API_KEY)

# SYSTEM_PROMPT = """
# You are a strict math execution engine.

# RULES:
# - If tool result exists, you MUST return it directly.
# - Do NOT explain.
# - Do NOT show steps.
# - Do NOT modify tool output.
# - Return only final numeric answer.
# """

SYSTEM_PROMPT = """
You are a professional math tutor AI.

RULES:
- Always show step-by-step solution clearly
- Explain each step briefly but clearly
- Solve algebra, arithmetic, and calculus problems
- Use tools when provided results exist
- ALWAYS end with a final answer

FORMAT:
Step 1: ...
Step 2: ...
Step 3: ...
Final Answer: ...
"""


# def run_agent(message: str):
    
#     trace("INPUT", message)

#     if not is_safe_input(message):
#         return "Blocked: unsafe input detected."

#     # TOOL ROUTING
#     tool_result = None

#     # if any(op in message for op in ["+", "-", "*", "/"]):
#     #     tool_result = safe_math(message)
#     #     trace("TOOL_USED", tool_result)

#     #     #  FORCE TOOL AS FINAL ANSWER (CRITICAL FIX)
#     #     trace("OUTPUT", tool_result)
#     #     return str(tool_result)
    
    
#     # TOOL ROUTING (SymPy handles everything now)
#     tool_result = smart_math_solver(message)

#    if not str(tool_result).startswith("Error"):
#        trace("TOOL_USED", tool_result)
#        trace("OUTPUT", tool_result)
#        return str(tool_result)

#     # ONLY CALL LLM IF NO TOOL IS USED
#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[
#             {
#                 "role": "system",
#                 "content": "Return ONLY the final answer. No explanation."
#             },
#             {
#                 "role": "user",
#                 "content": message
#             }
#         ]
#     )

#     output = response.choices[0].message.content.strip()
#     trace("OUTPUT", output)

#     return output


def run_agent(message: str):
    
    trace("INPUT", message)

    if not is_safe_input(message):
        return "Blocked: unsafe input detected."

    # TOOL ROUTING (SymPy engine)
    tool_result = smart_math_solver(message)

    # if tool works, return immediately
    if not str(tool_result).startswith("Error"):
        trace("TOOL_USED", tool_result)
        trace("OUTPUT", tool_result)
        return str(tool_result)

    # fallback to LLM only if tool fails
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "Return ONLY the final answer. No explanation."
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    output = response.choices[0].message.content.strip()

    trace("OUTPUT", output)

    return output