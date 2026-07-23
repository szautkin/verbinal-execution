"""Enable per-user site-packages for the image venv interpreter.

`/opt/venv` is root-owned and not writable by the Skaha session user. With user
site enabled, `python3 -m pip install --user <pkg>` installs under
`$PYTHONUSERBASE` (default `$HOME/.local`) and the same `python3` used by
`run_code` can import those packages on subsequent requests.
"""

from __future__ import annotations

import os
import site
import sys

site.ENABLE_USER_SITE = True

user_base = os.environ.get("PYTHONUSERBASE") or os.path.join(os.path.expanduser("~"), ".local")
ver = f"{sys.version_info.major}.{sys.version_info.minor}"
user_site = os.path.join(user_base, "lib", f"python{ver}", "site-packages")
site.addsitedir(user_site)
