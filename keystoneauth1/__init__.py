"""Stub package for ``keystoneauth1`` used in the test environment.

The real ``keystoneauth1`` library provides authentication utilities for OpenStack.
In this repository we only need enough of the package to satisfy import statements
in the ``cloudmesh`` code and the unit tests.  The stub implements the minimal
interfaces required by the code paths exercised by the tests.

This file deliberately does not expose any functionality – all useful symbols are
provided by sub‑modules (e.g. ``keystoneauth1.loading`` and ``keystoneauth1.exceptions``).
"""

# The package version is not important for the tests, but defining ``__all__``
# makes static analysis tools happier.
__all__ = ["loading", "exceptions", "session"]
