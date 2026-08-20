from .linalg.solve import solve
from .optimize.root import newton
from .integrate.quad import quad
from .optimize.minimize import minimize

from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("mini-scipy")
except PackageNotFoundError:
    __version__ = "0.2.1.dev0"

__all__ = ['solve', 'newton', 'quad', 'minimize']
