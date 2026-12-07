#include<stdio.h>
// to check if a number is even or odd

int main() {
//  even -> 1
//  odd -> 0
int x;
printf("enter a number : ");
scanf("%d", &x);
printf("%d", x % 2 == 0);
return 0;

}