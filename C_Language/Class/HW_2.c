#include<stdio.h>
// cube (n*n*n)

int main() {
    int n, cube;
    
    printf("enter a number : ");
    scanf("%d", &n);

    // cube calculation
    cube = n * n *n;
   printf("cube is : %d \n", cube);
   return 0;
}