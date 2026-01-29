# Deferred Graphics Updates in Allplan PythonParts

This repository shows a small context manager that temporarily disables
graphics engine updates in Allplan while multiple element operations are
performed.

This can significantly improve performance when modifying many elements
in a loop.

## Problem

When changing attributes or geometry of many elements in an Allplan PythonPart,
the graphics engine may redraw after each operation. This leads to unnecessary
performance overhead.

## Solution

Use a context manager that locks the graphics engine update before a batch
operation and unlocks it afterwards.

## Context Manager

See: `deferred_graphics.py`

## Example Usage

See: `example_usage.py`

The example renumbers elements while preventing intermediate redraws.

## Notes

- This code is intended to run inside Allplans PythonPart environment.
- It is not executable as a standalone Python script.
- The goal is to demonstrate the pattern, not to provide a full project.
