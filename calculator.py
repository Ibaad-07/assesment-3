
import ast
import operator

# Supported mathematical operations
operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

def evaluate(node):

    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    elif isinstance(node, ast.BinOp):
        left = evaluate(node.left)
        right = evaluate(node.right)

        op_type = type(node.op)

        if op_type not in operators:
            raise ValueError("Invalid operation")

        if op_type == ast.Div and right == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        return operators[op_type](left, right)

    elif isinstance(node, ast.UnaryOp):
        value = evaluate(node.operand)

        if isinstance(node.op, ast.USub):
            return -value

        if isinstance(node.op, ast.UAdd):
            return value

    raise ValueError("Invalid expression")


def calculate(expression):

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree.body)

        return format(result, ".12g")

    except ZeroDivisionError:
        return "Cannot divide by zero!"

    except Exception:
        return "Invalid Expression"
