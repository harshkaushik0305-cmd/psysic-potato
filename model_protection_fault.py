# Write a program to implement a model protection fault using formal verification techniques and validate correctness of access control policies

READ = 1
WRITE = 2
EXECUTE = 4

memory = {}
policies = {}
processes = {}

def map_page(page, frame):
    memory[page] = frame

def set_policy(pid, page, perm):
    if pid not in policies:
        policies[pid] = {}
    policies[pid][page] = perm

def add_process(pid):
    processes[pid] = True

def check_access(pid, page, mode):
    if pid not in policies or page not in policies[pid]:
        return False
    return (policies[pid][page] & mode) != 0

def protection_fault(pid, page, mode):
    print("PROTECTION FAULT:", "Process", pid, "Page", page, "Mode", mode)

def access_memory(pid, page, mode):
    if not check_access(pid, page, mode):
        protection_fault(pid, page, mode)
        return None
    if page not in memory:
        print("PAGE FAULT:", "Page", page)
        return None
    print("ACCESS GRANTED:", "Process", pid, "Page", page, "Mode", mode, "Frame", memory[page])
    return memory[page]

def verify_invariants():
    ok = True
    for pid in processes:
        if pid in policies:
            for page in policies[pid]:
                perm = policies[pid][page]
                if perm < 0 or perm > 7:
                    ok = False
    if ok:
        print("Invariant Check: VALID")
    else:
        print("Invariant Check: INVALID")

def verify_safety():
    for pid in processes:
        for page in memory:
            for mode in [READ, WRITE, EXECUTE]:
                allowed = check_access(pid, page, mode)
                if not allowed:
                    res = access_memory(pid, page, mode)
                    if res is not None:
                        print("Violation Detected")
                        return
    print("Safety Property Holds")

def simulate():
    add_process(1)
    add_process(2)

    map_page(0, 100)
    map_page(1, 200)

    set_policy(1, 0, READ | WRITE)
    set_policy(1, 1, READ)
    set_policy(2, 0, READ)
    set_policy(2, 1, EXECUTE)

    verify_invariants()
    verify_safety()

    access_memory(1, 0, READ)
    access_memory(1, 1, WRITE)
    access_memory(2, 1, EXECUTE)

if __name__ == "__main__":
    simulate()