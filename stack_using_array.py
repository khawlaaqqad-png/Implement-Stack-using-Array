class stack:
    def __init__(self, size = 5):
        self.size = size
        self.stack = []

    def push(self, val):
        if self.isFull():
            return print("stack Overflow")
        else:
            self.stack.append(val)

    def pop(self):
        if self.isEmpty():
            return False
        else:
            return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            return False
        else:
            return self.stack[-1]

    def isEmpty(self):
        return len(self.stack) == 0

    def isFull(self):
        return len(self.stack) == self.size

    def print_stack(self):
        print(self.stack)

st = stack()
st.push(10)
st.push(50)
st.push(60)
st.push(70)
st.push(80)
st.push(90)
print(st.isFull())
print(st.peek())
st.pop()
print(st.isFull())
print(st.peek())
st.print_stack()