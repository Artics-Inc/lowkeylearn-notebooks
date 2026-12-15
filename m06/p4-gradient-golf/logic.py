"""P4 Gradient Golf: gradient descent in 1-D."""


def course(x):
    """The golf course height. Two valleys: a local one near x ≈ -1.6 and the global one (the hole) near x ≈ 1.9."""
    return 0.1 * x ** 4 - 0.7 * x ** 2 - 0.3 * x + 2


def numerical_gradient(f, x, h=1e-5):
    return 0.0


def gd_step(x, grad, lr):
    return x


def run_descent(f, x0, lr, steps):
    return [x0]


def converged(path, tol=1e-3):
    return False
