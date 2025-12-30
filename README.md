# Agentic Console Application

A modular console-based agentic application simulating a simple LLM environment with state management, tool registries, and agent orchestration.

## Features
- **In-Memory Database**: Supports variable storage with `read`, `write`, and `reset`.
- **Stateful Logic**: Enforces a "load-before-use" constraint for variables.
- **Expression Engine**: Handles PEMDAS math, string concatenation, and boolean logic.
- **Agent Orchestration**: Dispatches commands to specific agents based on JSON blueprints.
- **Batching & Planning**: Supports chained commands (`;`) and execution planning.

## Setup
1. Ensure you have Python 3.9+ installed.
2. Clone this repository.
3. No external dependencies are required (Standard Library only).

## Usage
Run the application from the root directory:
```bash
python main.py
```

## Supported Commands
- ```read <VAR>```
- ```write <VAR> <VALUE>```
- ```reset```
- ```plan <COMMANDS>```
- Math expressions: ```A + 5, A * B```, etc.
- Batching: ```read A; A + 10; write A```