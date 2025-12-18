# Stack
# Gurbhag Sandhu
# 17/12/2025
# AS Computer Science
def get_size(top):
    return top + 1

def is_empty(top):
    return top == -1

def is_full(top,max_size):
    return top == max_size-1
    
def push(stack,top,max_size,item):
    if is_full(top,max_size):
        print("Overflow")
        return "Overflow"
    else:
        top = top + 1
        stack.append(item)
        print(f"Pushed {item}")
        return stack

def pop(stack, top):
    if is_empty(top):
        print("UNDERFLOW ERROR: Stack is empty!")
        print("Cannot pop from an empty stack.")
        return None, top
    item = stack[top]
    top = top - 1
    print(f"Popped '{item}' from the stack.")
    return item, top


def display_stack(stack, top):
    if is_empty(top):
        return
    print("TOP")
    for i in range(top, -1, -1):
        print(f" [{i}] {stack[i]}")
        print("BOTTOM")
        print(f"Size: {get_size(top)}/{len(stack)}")
   

 
def initialise_stack(max_size=10): # stack size
    stack = []
    top = -1 #stack is empty
    return stack,top,max_size
    
def peek(stack, top):
    if is_empty(top):
        print("Stack is empty - nothing to peek.")
        return None
    item = stack[top]
    print(f"Top item is: '{item}'")
    return item

def main():
    stack,top,max_size = initialise_stack()
    print(stack,top,max_size)
    item = input("Enter item:")
    is_full(top,max_size)
    new_stack = print(push(stack,top,max_size,item))
    
    pop(stack,top)
    peek(stack,top)
    
    
if (__name__ == "__main__"):
    main()
 

