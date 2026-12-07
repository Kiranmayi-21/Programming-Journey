#include<stdio.h>

void _printAddress(int *n);

int main() {
     int n = 4;

    printf("%p \n", &n);
    _printAddress(&n);
    printf("address of n is : %u \n, &n");
    return 0;
}
// call by reference
void _printAddress(int *n) {
    printf("address of n is : %u \n", n);
}

