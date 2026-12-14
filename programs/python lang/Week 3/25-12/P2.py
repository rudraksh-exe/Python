"""
P2  |  Fri 25 Dec 2026  |  pause at Patrick Loeber 4:31:05, after: Multithreading

WAP that pretends to download 3 files using three threads (time.sleep for the delay),
protects a shared counter of finished downloads with a Lock (with lock:), waits for all of
them with join() and prints the count. Then put 10 truck numbers into a queue.Queue and let
2 daemon worker threads take them out and print 'weighing <truck>' until the queue is empty,
using task_done() and q.join().
"""
