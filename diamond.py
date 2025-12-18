from abc import ABC, abstractmethod

# Base class (Abstract)
class A(ABC):
    def __init__(self):
        self.value = 10    # shared state (must not duplicate)

    @abstractmethod
    def foo(self):
        pass


# First derived class
class B(A):
    def __init__(self):
        super().__init__()   # cooperative inheritance

    def foo(self):
        return f"B foo(), value = {self.value}"


# Second derived class
class C(A):
    def __init__(self):
        super().__init__()   # cooperative inheritance

    def foo(self):
        return f"C foo(), value = {self.value}"


# Diamond resolution class
class D(B, C):
    def __init__(self):
        super().__init__()   # A initialized ONLY ONCE

    def foo(self):
        return (
            "D resolves diamond problem:\n"
            + B.foo(self) + "\n"
            + C.foo(self)
        )


# Runtime polymorphism
obj: A = D()   # object of D, reference of A
print(obj.foo())
