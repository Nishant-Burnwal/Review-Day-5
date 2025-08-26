text = "aB2C3dE4"

# map(function, iterable)
def transform_text(ch):
    if ch.isdigit():
        n = int(ch)
        return str(n ** 2) if n % 2 == 0 else str(n ** 3)
    elif ch.isalpha():
        return ch.lower() if ch.isupper() else ch.upper()  
    return ch

result = "".join(map(transform_text, text))
print(result)      
