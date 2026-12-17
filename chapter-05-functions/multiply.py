def make_mul(factor):
    def multiply(x):
        return factor * x
    return multiply

double = make_mul(2)
triple = make_mul(3)
print(double(5), triple(5))
