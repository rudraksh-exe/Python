"""
PY3.6.2  |  Sat 26 Dec 2026  |  pause at recluze 2:18:43, after: AsyncIO

WAP that pretends to download 3 files using three threads (time.sleep for the delay),
protects a shared counter of finished downloads with a Lock, and then does the same with
three asyncio coroutines run together with asyncio.gather. Print the time taken in each
case.
"""
