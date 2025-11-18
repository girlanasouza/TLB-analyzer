# Parâmetros Gerais
---
**Elementos por página**

$E_p=\frac{4096}{4}=1024$ elementos/página

---
**Páginas Matriz A**

$pages_A=\frac{M*K}{E_p}=\frac{128*1280}{1024}=\frac{163,840}{1024}=160$ páginas

---
**Página Matriz B**

$pages_B=\frac{K*N}{E_p}=\frac{1280*192}{1024}=\frac{245,760}{1024}=240$ páginas

---

**Página Matriz C**

$pages_C=\frac{M*N}{E_p}=\frac{128*192}{1024}=\frac{24,576}{1024}=24$ páginas

---



# Análise por Matriz

---

## Matriz C (estacionária)

* **Total de acessos:** lida e escrita uma vez a cada elemento `i`, `j`

$Acessos_C = M * N * 2 = 128*192*2=49,152$  acessos

---
* **Análise dos resultados:** pa padrão de acesso para `C[i][j]`

1. acessa `C[i][j]` antes do loop em `k`
2. `for k in 0...K-1` acessa A e B
3. acessa `C[i][j]` depois do loop em `k`

---

Interação (i, j-1)
* o segundo acesso a `C[i, j-1]` causa um miss de capacidade recareegando a página de C ($P_c$) na TLB

Interação `(i, j)` - assumindo que `C[i, j]` está em $P_c$ 
* O primeiro acesso a `C[i, j]` encontra $P_c$ na TLB, isso resulta em um HIT 
* O loop `k` é executado e $P_c$ é ejetada da TLB
* O segundo acesso a `C[i, j]` não encontra mais $P_c$ na TLB -> Miss de capacidade

---

Padrão de 1 hit e 1 miss se repete exceto nos primeiro 24 acessos (misses compulsórios)

---

### Misses de capacidade para C
Ocorrem no segundo acesso de cada elemento

$MissesCap_C=M*N=128*192=24,576$

---

### Hits
Ocorrem no primeiro acesso de cada elemento, exceto quanto o elemento está em uma página nunca vista 

$Hits_C=(M*N)-pages_c=24,576-24=24,552$

---

## Matriz B
* **Total de acessos:** 

$Acessos_B = M * N * K = 128*192*1280=31,457,280$  acessos

---
**Stride em B** 

O acesso a B é `B[k][j]`. Com `j` fixo, o loop `k` percorre cada coluna da matriz

O `stride` ocorre entre `B[k][j]` e `B[k+1][j]` sendo N elementos 

$stride_bytes=N*4=192*4=768$ bytes

Alguns acessos em k podem cair na mesma página 

Uma nova página é acessada a cada $\frac{4096}{768}=5,33$ iterações em `k`

---

**Páginas acessadas por coluna** 

Dentro de `k` (0 a 1279), o numero de páginas distintas de B que são acessadas é:

$PagesCol_B = 240$

A cada acesso a `i, j`, a coluna de B causa 240 misses

---
### Misses para B

**Misses totais**

$Misses_B = M*N*(PagesCol_B)=128*192*240=5,898,240$

**Misses de capacidade**

$MissesCap_B=Misses_B-MissesComp_B=5,898,240-5,898,000$

---
## Matriz B
* **Total de acessos:** 

$Acessos_A = M * N * K = 128*192*1280=31,457,280$  acessos

---
**Padrão de Acesso em A**
O acesso a A é `A[i][j]`. Para um `(i, j)` fixo no loop `k`, percorrendo uma linha da matriz A

---

**Páginas acessadas por linha**
Uma linha de A tem `K=1280` elementos

$PagesRow_A=\frac{K}{E_p}=\frac{1280}{1024}=2$ páginas

A cada execução do loop em k, o acesso a A causará apenas 2 misses na TLB 

---
### Misses para A

**Misses totais**
Ocorrem 2 misses para uma das M*N execuções do loop k

$Misses_A=M*N*PagesRow_A=128*192*2=49,152$

**Misses de capacidade**

$$MissesCap_A=Misses_A-MissesComp_A=49,152-160=48,992$$
