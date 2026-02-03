import json
from typing import List, Dict, Any
from ..tools.base import BaseTool
from ..memory.context import Memory
import openai
import os

class AgentExecutor:
    def __init__(self, tools: List[BaseTool], memory: Memory, model: str = "gpt-4o"):
        self.tools = {t.name: t for t in tools}
        self.memory = memory
        self.model = model
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def _get_system_prompt(self) -> str:
        tool_descriptions = "\n".join([f"- {t.name}: {t.description}" for t in self.tools.values()])
        return f"""You are Dev-Synthetix, a powerful autonomous coding agent.
You have access to the following tools:
{tool_descriptions}

Use a "Reasoning then Acting" (ReAct) pattern.
When you need to use a tool, output a JSON object in this format:
{{"thought": "Your reasoning here", "tool": "tool_name", "args": {{"arg1": "value1"}}}}

If you have the final answer, output:
{{"thought": "Final summary", "answer": "The final response to the user"}}

Stay focused on the user's request and be efficient.
"""

    def run(self, user_input: str):
        if not self.memory.get_messages():
            self.memory.add_message("system", self._get_system_prompt())
        
        self.memory.add_message("user", user_input)

        for _ in range(10):  # Limit iterations
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=self.memory.get_messages(),
                    response_format={"type": "json_object"}
                )
                
                content = response.choices[0].message.content
                data = json.loads(content)
            except Exception as e:
                return f"Error during LLM interaction: {str(e)}", "LLM failure"
            
            self.memory.add_message("assistant", content)

            if "answer" in data:
                return data["answer"], data["thought"]

            if "tool" in data:
                tool_name = data["tool"]
                args = data.get("args", {})
                
                if tool_name in self.tools:
                    tool_output = self.tools[tool_name].run(**args)
                    self.memory.add_message("system", f"Tool Output ({tool_name}):\n{tool_output}")
                else:
                    self.memory.add_message("system", f"Error: Tool '{tool_name}' not found.")
            else:
                break
        
        return "Failed to complete the task within the iteration limit.", "Iteration limit reached."
