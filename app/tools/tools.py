

def calculator(input_text: str):
    try:
        return str(eval(input_text))
    except:
        return "error"

def search(input_text: str):
    return f"results for '{input_text}'"