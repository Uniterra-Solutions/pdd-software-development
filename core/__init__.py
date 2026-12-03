"""Host-neutral core shared by the Hermes, DSH and Antigravity adapters.

Nothing here imports a host SDK. The adapters at the repository entry points are
thin: they hand a host context or a path to one of these modules.
"""
