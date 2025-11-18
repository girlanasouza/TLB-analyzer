import collections

class TLBSimulator:
    def __init__(self, tlb_size: int, page_size: int, trace_file="trace.txt"):
        self.tlb_size = tlb_size
        self.page_size = page_size
        
        self.tlb = collections.OrderedDict()
        self.seen_pages = set()  # páginas já vistas

        self.total_accesses = 0
        self.tlb_hits = 0
        self.tlb_misses_compulsory = 0
        self.tlb_misses_capacity = 0

        # Trace de endereços
        self.trace_file = open(trace_file, "w")

    def access_address(self, virtual_address: int):
        # escreve no trace
        self.trace_file.write(f"{virtual_address}\n")

        self.total_accesses += 1
        page_number = virtual_address // self.page_size
    
        if page_number in self.tlb:
            self.tlb_hits += 1
            self.tlb.move_to_end(page_number)
            return
        elif page_number not in self.seen_pages:  # MISS compulsório
            self.tlb_misses_compulsory += 1
            self.seen_pages.add(page_number)
        else:
            self.tlb_misses_capacity += 1
            
        if len(self.tlb) >= self.tlb_size:
            self.tlb.popitem(last=False)

        self.tlb[page_number] = page_number

    def close_trace(self):
        self.trace_file.close()

        # print(f"TLB atual: {list(self.tlb.keys())}")

        
    def print_stats(self):
        total_misses = self.tlb_misses_compulsory + self.tlb_misses_capacity
        
        hit_rate = (self.tlb_hits / self.total_accesses * 100) if self.total_accesses > 0 else 0
        miss_rate = (total_misses / self.total_accesses * 100) if self.total_accesses > 0 else 0
        
        """Imprime as estatísticas da simulação."""
        print(f"TLB Hits: {self.tlb_hits}")
        print(f"TLB Misses: {total_misses}")
        # print(f"Page Faults: {page_faults}")  # considerando que todo miss na TLB é uma falha de página