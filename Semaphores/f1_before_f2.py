import threading
import time

# list to record the order of execution
execution_order = []

# 1. Initialize a semaphore with a value of 0.
# This is crucial. If T2 starts first, it will wait immediately because the counter is 0.
flag = threading.Semaphore(0)

def F1():
    """Function for Thread 1."""
    print("Thread 1: Starting work in F1...")
    time.sleep(2)  # Simulate some work
    print("Thread 1: Finished work in F1.")
    execution_order.append("F1 Completed")

def F2():
    """Function for Thread 2."""
    print("Thread 2: Now executing F2...")
    time.sleep(1)  # Simulate some work
    print("Thread 2: Finished work in F2.")
    execution_order.append("F2 Completed")

def thread1_code():
    """
    Code for Thread 1 as per the pseudo-code.
    It calls F1 and then signals the semaphore.
    """
    print("Thread 1: Running.")
    F1()
    print("Thread 1: Signaling the flag (sem_signal).")
    flag.release() # This is sem_signal(flag)

def thread2_code():
    """
    Code for Thread 2 as per the pseudo-code.
    It waits for the semaphore signal before calling F2.
    """
    print("Thread 2: Running and waiting for the flag (sem_wait)...")
    flag.acquire() # This is sem_wait(flag)
    print("Thread 2: Flag received. Proceeding.")
    F2()

if __name__ == "__main__":
    # Create Thread objects
    T1 = threading.Thread(target=thread1_code)
    T2 = threading.Thread(target=thread2_code)

    print("Main: Starting threads...")

    # Start the threads. The order might not be guaranteed by the OS.
    # To demonstrate the semaphore's power, we can even start T2 first.
    T2.start()
    time.sleep(0.1) # small delay to encourage T2 to wait first
    T1.start()

    # Wait for both threads to complete their execution
    T1.join()
    T2.join()

    print("Main: Both threads have finished.")
    print("-" * 20)
    print("Final execution order recorded:", execution_order)
    print("-" * 20)

    # --- Testing the Concept ---
    # To verify it's working, we check if "F1 Completed" was recorded
    # before "F2 Completed".
    try:
        f1_index = execution_order.index("F1 Completed")
        f2_index = execution_order.index("F2 Completed")

        if f1_index < f2_index:
            print("Test Successful: F1 was executed before F2.")
        else:
            print("Test Failed: The execution order was incorrect.")
    except ValueError:
        print("Test Failed: Not all functions were recorded.")