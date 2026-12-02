"""Exception package stub for ``keystoneauth1``.

Only the ``EndpointNotFound`` exception is needed for the test suite.  It is
implemented in ``keystoneauth1.exceptions.catalog`` and re‑exported here for
convenient import paths.
"""

from .catalog import EndpointNotFound  # noqa: F401

__all__ = ["EndpointNotFound"]
