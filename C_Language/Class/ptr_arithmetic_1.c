#include<stdio.h>

int main() {
   int age = 22;
   int *ptr = &age;
   printf("ptr = %u \n", ptr);
   ptr++;  // incremented
   printf("ptr = %u \n", ptr);
   ptr--;  // decremented
   printf("ptr = %u \n", ptr);
   return 0;
}