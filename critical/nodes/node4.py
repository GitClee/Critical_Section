import socket
import threading
import time
import random

COORD_IP = '127.0.0.1'
PORT = 5000
node_failed = False

def run_node():
    global node_failed

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(0.5)
    my_id = f"Node_4"

    while True:
        time.sleep(random.uniform(2, 5))

        if node_failed:
            pause()
        sock.sendto(f"REQ {my_id}".encode(), (COORD_IP, PORT))

        if node_failed:
            pause()

        while not node_failed:
            try:
                sock.recv(1024)
                break
            except socket.timeout:
                continue

        time.sleep(random.uniform(2, 4))

        if node_failed:
            pause()

        sock.sendto(f"REL {my_id}".encode(), (COORD_IP, PORT))


def fail_node():
    global node_failed
    while True:
        val = random.uniform(0, 1)
        if val < 0.04:
            node_failed = True
        time.sleep(1)

def pause():
    global node_failed
    print("System paused...")
    time.sleep(random.uniform(20, 40))
    print("Resuming")
    node_failed = False


if __name__ == "__main__":
    t = threading.Thread(target=fail_node, daemon=True)
    t.start()

    run_node()