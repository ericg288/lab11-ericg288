# Intermediate programming practice: async and sockets.
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
"""
Plan format:
Step 1: Restate the problem
Step 2: Trying a small example
Step 3: Outline the steps
"""

import asyncio
import socket


async def gather_doubled(numbers):
    # Step 1: Run a small async task that returns n * 2, all at the same time, and return the results in the same order as numbers
    # Step 2: [1, 2, 3, 4] -> tasks double(1), double(2), double(3), double(4) run together -> gather gives [2, 4, 6, 8]
    # Step 3: Define a helper coroutine that gives back n * 2, make one per number, await asyncio.gather(*coros), then return the results as a list
    
    async def double(n):
        return n * 2

    results = await asyncio.gather(*(double(n) for n in numbers))
    return list(results)


async def fastest(jobs):
    # Step 1: Start every job at once, each sleeping for its delay, and return the label of the first one to finish
    # Step 2: [("A", 0.06), ("B", 0.02), ("C", 0.04)] -> all start sleeping -> B wakes first at 0.02s -> return "B"
    # Step 3: Define a helper that sleeps for delay then returns label, assign one per job, loop over asyncio.as_completed, return the first result

    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    for next_done in asyncio.as_completed([run_job(label, delay) for label, delay in jobs]):
        return await next_done


def echo_once(host, port, message):
    # Step 1: Create and connect a TCP socket to a host and port, send a message and receive the server's reply, and return it as a string
    # Step 2: ("127.0.0.1", 50011, "hello"), sends out b "hello", then the echo server sends back b"hello", it gets decoded, and it returns "hello"
    # Step 3: First create the TCP socket, connect it to (host, port), sendall(message.encode()), data = recv(1024), close the socket, finally return data.decode()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode())
        data = sock.recv(1024)
    return data.decode()


if __name__ == "__main__":
    main()
