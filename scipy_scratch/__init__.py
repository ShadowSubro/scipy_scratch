from importlib.metadata import version, PackageNotFoundError

from .integrate.quad import quad
from .linalg.solve import solve
from .linalg.det import det
from .optimize.minimize import minimize
from .optimize.root import newton

try:
    __version__ = version("scipy-scratch")
except PackageNotFoundError:
    __version__ = "0.2.1.dev0"

__all__ = ["__version__", "solve", "newton", "quad", "minimize", "det"]
