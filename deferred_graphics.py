"""Script used to define the `deferred_graphics_updates` context manager.

Copyright (c) 2026 SOIL-PARTS GmbH. 
Licensed under the MIT License. See LICENSE file in the project root.
"""

from contextlib import contextmanager
from typing import Iterator

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdpater


@contextmanager
def deferred_graphics_updates(document: AllplanElementAdpater.DocumentAdapter) -> Iterator[None]:
    """Context manager that defers graphics engine updates during execution.

    Locks the graphics engine update for the duration of the context block and
    unlocks it upon exit. This is useful for performance optimization when
    performing multiple operations that would otherwise trigger individual
    graphics engine redraws.

    Args:
        document: The Allplan document adapter to lock graphics updates for.
    Yields:
        None
    """
    AllplanBaseElements.DrawingService.LockGraphicsEngineUpdate(document, True)
    try:
        yield
    finally:
        AllplanBaseElements.DrawingService.LockGraphicsEngineUpdate(document, False)
