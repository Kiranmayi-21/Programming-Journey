#include<stdio.h>

int main() {
    //decrement operator 
    // --i( pre decrement operator)
    // i-- (post decrement operator)

    int i = 1;
    printf("%d \n", i--); //use , then decrease
    printf("%d \n", i);

    printf("%d \n", --i); //decrease, then use
    printf("%d \n", i);
    
    return 0;
}