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
        
        # Novas variáveis para rastrear substituições
        self.evicted_pages = set()  # páginas que já foram removidas da TLB
        self.eviction_count = 0     # contador de remoções
        self.last_evicted_page = None  # última página removida

    # Resetar estatísticas (para medir por fase)
    def reset_stats(self):
        self.total_accesses = 0
        self.tlb_hits = 0
        self.tlb_misses_compulsory = 0
        self.tlb_misses_capacity = 0
        self.evicted_pages = set()
        self.eviction_count = 0
        self.last_evicted_page = None

    # Retorna estatísticas atuais em dict (para logging mais flexível)
    def get_stats(self):
        total_misses = self.tlb_misses_compulsory + self.tlb_misses_capacity
        return {
            "accesses": self.total_accesses,
            "hits": self.tlb_hits,
            "misses": total_misses,
            "compulsory": self.tlb_misses_compulsory,
            "capacity": self.tlb_misses_capacity,
            "hit_rate": (self.tlb_hits / self.total_accesses * 100) if self.total_accesses > 0 else 0.0,
            "miss_rate": (total_misses / self.total_accesses * 100) if self.total_accesses > 0 else 0.0,
            "evictions": self.eviction_count
        }

    def print_phase_stats(self, phase_name=""):
        stats = self.get_stats()
        print(f"\n== Estatísticas da fase: {phase_name} ==")
        print(f"Acessos: {stats['accesses']:,}")
        print(f"Hits:    {stats['hits']:,} ({stats['hit_rate']:.2f}%)")
        print(f"Misses:  {stats['misses']:,} ({stats['miss_rate']:.2f}%)")
        print(f"  - Compulsórios: {stats['compulsory']:,}")
        print(f"  - Capacidade:   {stats['capacity']:,}")
        print(f"  - Remoções da TLB: {stats['evictions']:,}")

    def access_address(self, virtual_address: int):
        self.total_accesses += 1
        page_number = virtual_address // self.page_size
        
        print(f"\n--- Acesso {self.total_accesses} ---")
        print(f"Endereço virtual: {virtual_address} → Página: {page_number}")
        print(f"TLB antes: {list(self.tlb.keys())}")
    
        if page_number in self.tlb:
            self.tlb_hits += 1
            self.tlb.move_to_end(page_number)
            print(f"✓ HIT na página {page_number}")
            print(f"TLB depois: {list(self.tlb.keys())}")
            return
        elif page_number not in self.seen_pages:
            # MISS COMPULSÓRIO
            self.tlb_misses_compulsory += 1
            self.seen_pages.add(page_number)
            print(f"✗ MISS COMPULSÓRIO na página {page_number} (primeiro acesso)")
        else:
            # MISS DE CAPACIDADE
            self.tlb_misses_capacity += 1
            if page_number in self.evicted_pages:
                print(f"✗ MISS DE CAPACIDADE na página {page_number} (já foi removida antes!)")
            else:
                print(f"✗ MISS DE CAPACIDADE na página {page_number}")
            
        # Verifica se precisa remover uma página da TLB
        evicted_page = None
        if len(self.tlb) >= self.tlb_size:
            evicted_page, _ = self.tlb.popitem(last=False)
            self.evicted_pages.add(evicted_page)
            self.eviction_count += 1
            self.last_evicted_page = evicted_page
            print(f"🚨 TLB CHEIA! Página {evicted_page} foi REMOVIDA")
        
        # Adiciona a nova página
        self.tlb[page_number] = page_number
        print(f"✓ Página {page_number} adicionada na TLB")
        print(f"TLB depois: {list(self.tlb.keys())}")
        
        # Informações adicionais
        if evicted_page:
            print(f"⚠️  ATENÇÃO: Página {evicted_page} foi removida e pode ser necessária novamente!")
        if self.last_evicted_page == page_number:
            print(f"🔄 REUSO IMEDIATO: Página {page_number} foi removida e agora está sendo reutilizada!")

    def get_eviction_info(self):
        """Retorna informações sobre as remoções"""
        return {
            "total_evictions": self.eviction_count,
            "evicted_pages": list(self.evicted_pages),
            "last_evicted": self.last_evicted_page,
            "tlb_usage": f"{len(self.tlb)}/{self.tlb_size}",
            "unique_pages_seen": len(self.seen_pages)
        }
        
    def print_stats(self):
        total_misses = self.tlb_misses_compulsory + self.tlb_misses_capacity
        
        hit_rate = (self.tlb_hits / self.total_accesses * 100) if self.total_accesses > 0 else 0
        miss_rate = (total_misses / self.total_accesses * 100) if self.total_accesses > 0 else 0
        
        eviction_info = self.get_eviction_info()
        
        print("-" * 50)
        print("Estatísticas da Simulação da TLB")
        print("-" * 50)
        print(f"Total de Acessos à Memória: {self.total_accesses:,}")
        print(f"Acertos (Hits) na TLB:       {self.tlb_hits:,} ({hit_rate:.2f}%)")
        print(f"Faltas (Misses) na TLB:      {total_misses:,} ({miss_rate:.2f}%)")
        print(f"  - Misses Compulsórios:     {self.tlb_misses_compulsory:,}")
        print(f"  - Misses de Capacidade:    {self.tlb_misses_capacity:,}")
        print(f"Remoções da TLB:            {eviction_info['total_evictions']:,}")
        print(f"Páginas únicas acessadas:   {eviction_info['unique_pages_seen']:,}")
        print(f"Uso atual da TLB:           {eviction_info['tlb_usage']}")
        if eviction_info['last_evicted'] is not None:
            print(f"Última página removida:     {eviction_info['last_evicted']}")
        print("-" * 50)