"""Example script used to define show how the `deferred_graphics_updates` context manager works.

Copyright (c) 2026 SOIL-PARTS GmbH. 
Licensed under the MIT License. See LICENSE file in the project root.
"""

import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter

from deferred_graphics import deferred_graphics_updates


def number_all_elements(document: AllplanElementAdapter.DocumentAdapter) -> None:
    """Renumber all elements without triggering repeated redraws.

    Args:
        document: the Allplan document adapter.
    """
    current_df_elements = AllplanBaseElements.ElementsSelectService.SelectAllElements(document)

    with deferred_graphics_updates(document):
        for number, element in enumerate(current_df_elements):
            AllplanBaseElements.ElementsAttributeService.ChangeAttribute(
                507,
                str(number),
                AllplanElementAdapter.BaseElementAdapterList([element])
            )
