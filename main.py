from memm import MemorySimulator


from tlb import TLBSimulator

mem_simulator = MemorySimulator(page_size=4096, num_tlb_entries=16, num_frames=64)

tlbsim = TLBSimulator(tlb_size=16, page_size=4096)

arq_test = open("trace.txt", "r")

for addr in arq_test:
    mem_simulator.access_memory(int(addr))
    # tlbsim.access_address(int(addr))
mem_simulator.print_statistics()
# tlbsim.print_stats()

