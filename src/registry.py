import ast
import operator


class ToolRegistry:
    def evaluate_expression(self, expression: str, context: dict):
        local_scope = context.copy()
        local_scope.update({'true': 1, 'false': 0})

        try:
            # We use eval for PEMDAS support provided natively by Python.
            # In a production environment, we would use ast.parse for safety.
            result = eval(expression, {"__builtins__": {}}, local_scope)
            return result
        except NameError as exception:
            missing_var = str(exception).split("'")[1]
            raise ValueError(f"<ERROR: VAR NOT LOADED: {missing_var}>")
        except Exception as exception:
            return f"<ERROR: {str(exception)}>"

    @staticmethod
    def identify_tools_in_command(command: str) -> list[str]:
        detected = []
        if command.startswith("read"):
            detected.append("read")
        if command.startswith("write"):
            detected.append("write")

        # Operators
        for op in ['+', '-', '*', '/']:
            if op in command:
                detected.append(op)

        return detected
