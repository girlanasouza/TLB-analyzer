import collections

class TLBSimulator:
    def __init__(self, tlb_size: int, page_size: int):            
        self.tlb_size = tlb_size
        self.page_size = page_size
        
        self.tlb = collections.OrderedDict()
        
        self.seen_pages = set() # conjunto para rastrear páginas já vistas
        
        self.total_accesses = 0
        self.tlb_hits = 0
        self.tlb_misses_compulsory = 0
        self.tlb_misses_capacity = 0

    def access_address(self, virtual_address: int):
        self.total_accesses += 1

        page_number = virtual_address // self.page_size
    
        if page_number in self.tlb:
            self.tlb_hits += 1
            self.tlb.move_to_end(page_number)
            return
        elif page_number not in self.seen_pages: # se a página nunca foi vista antes é um MISS COMPULSÓRIO
            self.tlb_misses_compulsory += 1
            self.seen_pages.add(page_number) # adiciona a página ao conjunto de páginas vistas
        else:
            self.tlb_misses_capacity += 1
            
        if len(self.tlb) >= self.tlb_size:
            self.tlb.popitem(last=False)

        self.tlb[page_number] = page_number


        
    def print_stats(self):
        total_misses = self.tlb_misses_compulsory + self.tlb_misses_capacity
        
        hit_rate = (self.tlb_hits / self.total_accesses * 100) if self.total_accesses > 0 else 0
        miss_rate = (total_misses / self.total_accesses * 100) if self.total_accesses > 0 else 0
        
        if total_misses > 0:
            ratio_non_compulsory = self.tlb_misses_capacity / total_misses * 100
        else:
            ratio_non_compulsory = 0
            
        print("-" * 40)
        print("Estatísticas da Simulação da TLB")
        print("-" * 40)
        print(f"Total de Acessos à Memória: {self.total_accesses:,}")
        print(f"Acertos (Hits) na TLB:       {self.tlb_hits:,} ({hit_rate:.2f}%)")
        print(f"Faltas (Misses) na TLB:      {total_misses:,} ({miss_rate:.2f}%)")
        print(f"  - Misses Compulsórios:     {self.tlb_misses_compulsory:,}")
        print(f"  - Misses de Capacidade:    {self.tlb_misses_capacity:,}")
        print("-" * 40)
        # print(f"Razão (Não-Compulsórios / Total de Misses): {ratio_non_compulsory:.2f}%")
        # print("-" * 40)