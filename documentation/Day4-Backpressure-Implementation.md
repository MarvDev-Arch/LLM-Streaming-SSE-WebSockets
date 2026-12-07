# Day 4 – Backpressure and Token Delivery

## Objective
Understand how backpressure controls token delivery when a consumer processes data slower than a producer generates it.

## Practical Implementation
- Created a producer-consumer system using Python asyncio.
- Implemented an asynchronous queue.
- Set the queue capacity to 3 using `asyncio.Queue(maxsize=3)`.
- Simulated a slow consumer using `asyncio.sleep(1)`.
- Tested token production and consumption successfully.

## What I Learned
- How backpressure works.
- How bounded queues control buffering.
- How producer-consumer communication works.
- How to manage token delivery when clients are slow.

## Status
Day 4 – Completed.