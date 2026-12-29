"""Standard-library helpers that changed in Python 3.9."""

import hashlib
import sys
from importlib import resources

try:
    from asyncio import to_thread
except ImportError:  # Python 3.8
    from asyncio import get_running_loop
    from contextvars import copy_context
    from functools import partial

    async def to_thread(func, /, *args, **kwargs):
        """Run blocking work in the default executor with the caller's context."""
        call = partial(copy_context().run, func, *args, **kwargs)
        return await get_running_loop().run_in_executor(None, call)


def read_package_text(package, filename):
    """Read a UTF-8 resource from a package, including zip imports."""
    if hasattr(resources, 'files'):
        return resources.files(package).joinpath(filename).read_text(encoding='utf-8')
    return resources.read_text(package, filename, encoding='utf-8')  # Python 3.8


def fingerprint_md5(text):
    """MD5 is a wire fingerprint identifier, not a security check."""
    data = text.encode('ascii')
    if sys.version_info < (3, 9):
        return hashlib.md5(data).hexdigest()
    return hashlib.md5(data, usedforsecurity=False).hexdigest()
