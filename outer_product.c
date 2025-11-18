#include <stdlib.h>
#include <stdio.h>

void init_mat(int m, int n, double C[m][n]){
    for (int i=0; i<m; i++)
        for (int j=0; j<n; j++)
            C[i][j] = 0.0;
}

// M, N, K: dimensões da multiplicação de matrizes no formato: C[M][K] = A[M][K] * B[K][N]
void outer_product(int m, int k, int n, 
                    double A[m][k],
                    double B[k][n],
                    double C[m][n]
                ) {
    for (int p=0; p<k; p++)
        for (int i=0; i<m; i++)
            for (int j=0; j<n; j++)
                C[i][j] += A[i][p] * B[p][j];

}

int main() {
    int m=2, k=2, n=2;
    double A[2][2] = {
        {1, 2},
        {3, 4}
    };
    double B[2][2] = {
        {5, 6},
        {7, 8}
    };
    double C[2][2];
    
    init_mat(m, n, C);
    outer_product(m, k, n, A, B, C);

    printf("Resultado C\n");
    for (int i=0; i<m; i++){
        for (int j=0; j<n; j++){
            printf("%6.2f ", C[i][j]);
        }
        printf("\n");
    }

}