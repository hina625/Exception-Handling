
# SyntaxError

try:
    code = "if True print('Hello')"
    compile(code, "<string>", "exec")

except SyntaxError:
    print("Error: There is a syntax mistake.")
