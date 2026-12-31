"""Entry point for ``pip install``.

Hermes loads an SDK ``plugin`` only from a plugin folder, not from a model provider installed with
pip. This module registers the same profile through ``register_provider``, which Hermes documents
for pip packages. The ``clinepass`` folder, which the catalog installs, does not use it.
"""

from clinepass import build_profile


def register() -> None:
    from providers import register_provider

    register_provider(build_profile())
