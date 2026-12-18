import io
import contextlib
import timeit

import original
import refactored

ARGS = ("Иван", 20, True, 1000, 3, 10, "Москва")
N = 100000


def bench(module):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        return timeit.timeit(
            lambda: module.calculate_order(*ARGS),
            number=N
        )


print("original:", bench(original))
print("refactored:", bench(refactored))