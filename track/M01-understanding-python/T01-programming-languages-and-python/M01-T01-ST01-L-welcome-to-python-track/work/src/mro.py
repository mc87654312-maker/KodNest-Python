1.
class A:
    def show(self):
        print("This is A")


class B(A):
    def show(self):
        print("This is B")


class C(A):
    def show(self):
        print("This is C")


class D(B, C):
    pass


# Creating an instance
d = D()
d.show()  # Output: This is B

print(D.__mro__)  # Tuple of classes in MRO order
print(D.mro())    # List of classes in MRO order

print("------------------------------------------------------------------------------")

class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


class E(C):
    pass


class F(D, E):
    pass


print(F.mro())
# [F, D, B, E, C, A, object]

print("----------------------------------------------------------------------------------")