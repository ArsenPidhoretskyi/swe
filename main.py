import sys
import shlex
from src.database import Database
from src.registry import ToolRegistry
from src.orchestrator import Orchestrator


def main():
    db = Database()
    registry = ToolRegistry()
    orchestrator = Orchestrator()

    print("Agentic Application initialized. Type 'exit' to quit.")

    while True:
        try:
            user_input = input("> ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit"]:
                break

            commands = [cmd.strip() for cmd in user_input.split(";")]

            is_plan_mode = False
            if commands[0].startswith("plan "):
                is_plan_mode = True
                commands[0] = commands[0][5:].strip()

            last_result = None

            for i, cmd in enumerate(commands):
                if not cmd:
                    continue

                detected_tools = registry.identify_tools_in_command(cmd)
                agent = orchestrator.get_agent_for_command(detected_tools)
                agent_name = agent.name if agent else "System"

                if is_plan_mode:
                    print(f"{cmd}: {agent_name}")
                    continue

                try:
                    if cmd == "reset":
                        db.reset()
                        last_result = "Reset Complete"

                    elif cmd.startswith("read "):
                        var_name = cmd.split(" ")[1]
                        val = db.read(var_name)
                        print(val)
                        last_result = val

                    elif cmd.startswith("write "):
                        parts = shlex.split(cmd)
                        var_name = parts[1]

                        if len(parts) == 2:
                            if last_result is None:
                                print("<ERROR: No value to infer for write>")
                                continue
                            val_to_write = last_result
                        else:
                            expr = " ".join(parts[2:])
                            try:
                                val_to_write = registry.evaluate_expression(expr, db.get_context())
                            except:
                                val_to_write = parts[2]

                        db.write(var_name, val_to_write)
                        last_result = val_to_write

                    else:
                        result = registry.evaluate_expression(cmd, db.get_context())
                        print(result)
                        last_result = result

                except ValueError as exception:
                    print(exception)
                except Exception as exception:
                    print(f"<ERROR: {exception}>")

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as exception:
            print(f"Critical Error: {exception}")


if __name__ == "__main__":
    main()
