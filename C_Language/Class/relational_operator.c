#include<stdio.h>

int main() {
    // case 1
    printf("%d \n",  4 == 4); 
    // true
    printf("%d \n", 4 == 3);
    // false

    // case 2
    printf("%d \n", 3 > 4);
    // false
    printf("%d \n", 3 >= 3);
    // true

    // case 3
    printf("%d \n", 4 < 3);
    // false 
    printf("%d \n", 3 <= 3);
    // true

    // case 4
    printf("%d \n", 4 != 4);
    // false
    printf("%d \n", 4 == 4);
    // true
    printf("%d \n", 4 != 3);
    // true
    printf("%d \n", 4 == 3);
    // false
    
    return 0;
}