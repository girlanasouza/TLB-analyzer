import collections

class MemorySimulator:
    def __init__(self, page_size, num_tlb_entries, num_frames):
        self.page_size = page_size
        self.num_tlb_entries = num_tlb_entries
        self.num_frames = num_frames

        # Estruturas principais
        self.tlb = collections.OrderedDict()     # {page_number: frame_number}
        self.page_table = {}                     # {page_number: frame_number}
        self.frames = collections.OrderedDict()  # {frame_number: page_number} -> LRU global

        # Estatísticas
        self.tlb_hits = 0
        self.tlb_misses = 0
        self.page_faults = 0

    def access_memory(self, virtual_address: int):
        page_number = virtual_address // self.page_size

        if page_number in self.tlb:
            self.tlb_hits += 1
            frame_number = self.tlb[page_number]
            self.tlb.move_to_end(page_number)
            self.frames.move_to_end(frame_number)
            return
        else:
            self.tlb_misses += 1
            if page_number in self.page_table:
                frame_number = self.page_table[page_number]
                self.frames.move_to_end(frame_number)
            else:
                self.page_faults += 1
                frame_number = self.allocate_frame(page_number)
                self.frames.move_to_end(frame_number)
                self.page_table[page_number] = frame_number

            # Atualiza TLB
            self.insert_tlb(page_number, frame_number)

    def allocate_frame(self, page_number):
        if len(self.frames) < self.num_frames:
            frame_number = len(self.frames)
            self.frames[frame_number] = page_number
            return frame_number

        # Substituição LRU global
        victim_frame, victim_page = self.frames.popitem(last=False)
        # popitem remove e retorna o ulitmo par inserido
        if victim_page in self.page_table:
            del self.page_table[victim_page]
        if victim_page in self.tlb:
            del self.tlb[victim_page]

        # Reutiliza o frame
        self.frames[victim_frame] = page_number
        return victim_frame

    def insert_tlb(self, page_number, frame_number):
        if page_number in self.tlb:
            self.tlb.move_to_end(page_number)
        else:
            if len(self.tlb) >= self.num_tlb_entries:
                self.tlb.popitem(last=False)
            self.tlb[page_number] = frame_number

    def print_statistics(self):
        print("=" * 60)
        print("SIMULADOR DE MEMÓRIA - Estatísticas de Acesso")
        print("=" * 60)
        print(f"Política de Substituição:   LRU (TLB e Memória)")
        print(f"Tamanho da Página:          {self.page_size} bytes")
        print(f"Entradas na TLB:            {self.num_tlb_entries}")
        print(f"Número de Frames:           {self.num_frames}")
        print("-" * 60)
        print(f"TLB Hits:                   {self.tlb_hits:,}")
        print(f"TLB Misses:                 {self.tlb_misses:,}")
        print(f"Page Faults:                {self.page_faults:,}")
        print("=" * 60)
