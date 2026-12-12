import re
import sys

module_name = "{{ cookiecutter.module_name }}"

if not re.match(r"^[a-z_][a-z0-9_]*$", module_name):
    print(
        "ERROR: module_name '{}' is not a valid Python package name "
        "(lowercase letters, digits, underscores).".format(module_name)
    )
    sys.exit(1)
