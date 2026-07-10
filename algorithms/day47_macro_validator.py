pairs = {'}':'{', ')':'(', ']':'['}
stack = []
matn = input("type")
is_valid = True
for letter in matn:
    if letter in pairs.values():
        stack.append(letter)
        print(f"Added {letter} -> Stack: {stack}")  # برای اینکه ببینی چطور پر میشه
    elif letter in pairs.keys():
        if len(stack)==0:
            is_valid = False
            break
        top_element = stack.pop()
        print(f"Popped {top_element} to match {letter} -> Stack: {stack}")  # برای اینکه ببینی چطور خالی میشه
        if pairs[letter] != top_element:

            is_valid = False
            break
if len(stack)!=0:
    is_valid = False
print(is_valid)
print(stack)
