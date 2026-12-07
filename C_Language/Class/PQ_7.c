#include<stdio.h>

int main() {
    printf("%d", 8^8); 
    // valid
   
    int x; int y = x;
    // valid
   
    // int x , int y = x;
    // invalid, using and declaring in same line

    char stars = '*';
    // invalid
    return 0;
}