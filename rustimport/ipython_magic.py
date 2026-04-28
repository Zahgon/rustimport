import hashlib
import importlib.util
import subprocess
import sys
import time
from importlib.machinery import ExtensionFileLoader
from importlib.metadata import version
from pathlib import Path
from shutil import which

from IPython.core import magic_arguments
from IPython.core.magic import Magics, cell_magic, magics_class

try:
    from IPython.paths import get_ipython_cache_dir
except ImportError:
    # older IPython version
    from IPython.utils.path import get_ipython_cache_dir


@magics_class
class RustImportIPython(Magics):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._loaded_module = set()
        rustc = which("rustc")
        self._rust_version = subprocess.check_output([rustc, "--version"]).decode(
            "utf8"
        )
        self._python_version = sys.version_info
        self._rustimport_version = version("rustimport")

    def _find_compiled_file(self, module_name, lib_path):
        # Find compiled file
        pass

    @cell_magic
    @magic_arguments.magic_arguments()
    @magic_arguments.argument(
        "-r",
        "--release",
        action="store_true",
        default=False,
        help="Build release-optimized binaries (toggle's cargo's --release flag).",
    )
    @magic_arguments.argument(
        "-f",
        "--force",
        action="store_true",
        default=False,
        help="Force rebuild.",
    )
    @magic_arguments.argument(
        "--module-path-variable",
        type=str,
        default="",
        help="Variable to store path of module",
    )
    def rustimport(self, line: str, cell: str):
        pass
