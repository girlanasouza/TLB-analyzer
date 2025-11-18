TLB_SIZE = 16
PAGE_SIZE = 4096
ELEMENT_SIZE = 4  

N_STEP = 16384
K_STEP = 128
M_STEP = 128

NN_STEP = 24
MM_STEP = 16
KK_STEP = 4

M = 256
N = 16384
K = 256

LDA = 256
LDB = 16384
LDC = 16384

SIZE_A = M * K * ELEMENT_SIZE
SIZE_B = K * N * ELEMENT_SIZE

BASE_A = 0
BASE_B = BASE_A + SIZE_A
BASE_C = BASE_B + SIZE_B

simulator = tlb.TLBSimulator(tlb_size=TLB_SIZE, page_size=PAGE_SIZE)
print("Iniciando simulação (modelo sem packing)...")

for nn in range(0, 16384, N_STEP):
    for kk in range(0, 256, K_STEP):
        for mm in range(0, 256, M_STEP):
            for n in range(nn, nn + N_STEP, NN_STEP):
                for m in range(mm, mm + M_STEP, MM_STEP):  # microkernel 128x24

                    a = BASE_A + m * LDA * ELEMENT_SIZE + kk * ELEMENT_SIZE
                    b = BASE_B + kk * LDB * ELEMENT_SIZE + n * ELEMENT_SIZE
                    c = BASE_C + m * LDC * ELEMENT_SIZE + n * ELEMENT_SIZE

                    #initialize registers
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)

                    for k in range(kk, kk+K_STEP, KK_STEP):  # passo 4

                        simulator.access_address(a+0*LDA*ELEMENT_SIZE+k*ELEMENT_SIZE)
                        simulator.access_address(a+1*LDA*ELEMENT_SIZE+k*ELEMENT_SIZE)
                        simulator.access_address(a+2*LDA*ELEMENT_SIZE+k*ELEMENT_SIZE)
                        simulator.access_address(a+3*LDA*ELEMENT_SIZE+k*ELEMENT_SIZE)

                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+0*ELEMENT_SIZE)
                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+1*ELEMENT_SIZE)
                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+2*ELEMENT_SIZE)
                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+3*ELEMENT_SIZE)
                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+4*ELEMENT_SIZE)
                        simulator.access_address(b+k*LDB*ELEMENT_SIZE+5*ELEMENT_SIZE)

                    #save registers
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+0*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+1*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+2*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+4*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+8*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+12*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+16*ELEMENT_SIZE)
                    simulator.access_address(c+3*LDC*ELEMENT_SIZE+20*ELEMENT_SIZE)

print("\nSimulação Concluída!")
simulator.print_stats()