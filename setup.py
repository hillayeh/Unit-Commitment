import os
import re

import setuptools

PACKAGE_NAME = 'epslab'

# dynamic versions
current_path = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(current_path, PACKAGE_NAME, 'version.py'), 'rt') as f:
    version_line = f.read()

m = re.search(r"^__version__ = ['\"]([^'\"]*)['\"]", version_line, re.M)
__version__ = m.group(1)

# setuptools
setuptools.setup(
    version=__version__,  # versions '0.0.x' are unstable and subject to refactor
)
