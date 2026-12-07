#include<stdio.h>
// perimeter of a rectangle

int main() {
    int a , b , perimeter;
     printf("enter side a : ");
     scanf("%d", &a);

     printf("enter side b : ");
     scanf("%d", &b);
    
    //  calculate perimeter of a rectangle
     perimeter = 2 * (a + b);
     printf ("peimeter of a rectangle is :  %d \n", perimeter);
     return 0;
     
}