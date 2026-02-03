# Dev-Synthetix 🤖

**Dev-Synthetix** is a powerful, autonomous coding agent CLI designed to run safely and efficiently in your local environment. Think of it as a local Claude Code or GitHub Copilot CLI, but with a focus on safety, project awareness, and a beautiful terminal user interface.

## Features

- 🧠 **Autonomous ReAct Agent**: Reasoning and Acting loop for complex task solving.
- 🛡️ **Safe Mode**: Always asks for permission before executing shell commands.
- 📂 **Project Aware**: Automatically respects `.gitignore` and understands your project structure.
- 🎨 **Beautiful TUI**: Rich terminal output with syntax highlighting and progress indicators.
- 🛠️ **Extensible Toolset**: Built-in tools for file manipulation, shell execution, and more.
- 📦 **Sandbox Ready**: Abstracted execution layer, ready for Docker integration.

## Installation

```bash
git clone https://github.com/synthetix-ai/dev-synthetix.git
cd dev-synthetix
pip install -e .
```

## Usage

Set up your OpenAI API key:

```bash
export OPENAI_API_KEY='your-api-key'
```

Start the agent:

```bash
synthetix chat
```

Or give it a specific task:

```bash
synthetix run "Refactor the authentication logic in auth.py"
```

## Architecture

- `agent/`: The core reasoning loop and LLM interaction logic.
- `tools/`: Atomic tools for the agent (Read, Write, Edit, Shell).
- `sandbox/`: Execution environment abstraction.
- `memory/`: Short-term context and conversation history management.

## Safety First

Dev-Synthetix is built with a "Safety First" philosophy. Every shell command is presented to the user for approval before execution when in Safe Mode (default).

## License

MIT
