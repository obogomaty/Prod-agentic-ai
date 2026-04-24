# from sympy import sympify

# def safe_math(expression: str):
#      try:
#          return str(sympify(expression))
#      except:
#         return "Invalid math expression"




# from sympy import symbols, Eq, solve, sympify, diff, integrate

# def smart_math_solver(input_text: str):
#     try:
#         text = input_text.lower().strip()
#         x = symbols('x')

#         # algebra solve
#         if "=" in text:
#             expr = text.replace("solve", "").strip()
#             left, right = expr.split("=")
#             equation = Eq(sympify(left), sympify(right))
#             return solve(equation, x)

#         # derivative
#         if text.startswith("differentiate"):
#             expr = text.replace("differentiate", "").strip()
#             return diff(sympify(expr), x)

#         # integration
#         if text.startswith("integrate"):
#             expr = text.replace("integrate", "").strip()
#             return integrate(sympify(expr), x)

#         # fallback math
#         return sympify(text)

#     except Exception as e:
#         return f"Error: {str(e)}"


# from sympy import symbols, Eq, solve, sympify, diff, integrate

# def safe_math(input_text: str):
#     try:
#         text = input_text.lower().strip()

#         # remove "solve" keyword
#         if text.startswith("solve"):
#             expr = text.replace("solve", "").strip()

#             if "=" in expr:
#                 left, right = expr.split("=")
#                 x = symbols('x')
#                 equation = Eq(sympify(left), sympify(right))
#                 return solve(equation, x)

#         # derivative
#         if text.startswith("differentiate"):
#             expr = text.replace("differentiate", "").strip()
#             x = symbols('x')
#             return diff(sympify(expr), x)

#         # integration
#         if text.startswith("integrate"):
#             expr = text.replace("integrate", "").strip()
#             x = symbols('x')
#             return integrate(sympify(expr), x)

#         # normal math (3 + 3, 2*5 etc)
#         return sympify(text)

#     except Exception as e:
#         return f"Error: {str(e)}"


from sympy import symbols, Eq, solve, sympify, diff, integrate

def smart_math_solver(input_text: str):
    try:
        text = input_text.lower().strip()

        if text.startswith("solve"):
            expr = text.replace("solve", "").strip()

            if "=" in expr:
                left, right = expr.split("=")
                x = symbols('x')
                equation = Eq(sympify(left), sympify(right))
                return solve(equation, x)

        if text.startswith("differentiate"):
            expr = text.replace("differentiate", "").strip()
            x = symbols('x')
            return diff(sympify(expr), x)

        if text.startswith("integrate"):
            expr = text.replace("integrate", "").strip()
            x = symbols('x')
            return integrate(sympify(expr), x)

        return sympify(text)

    except Exception as e:
        return f"Error: {str(e)}"