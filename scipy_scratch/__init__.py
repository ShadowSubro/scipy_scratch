from .linalg.solve import solve
from .optimize.root import newton
from .integrate.quad import quad
from .optimize.minimize import minima

__all__ = ['solve', 'newton', 'quad', 'minima']