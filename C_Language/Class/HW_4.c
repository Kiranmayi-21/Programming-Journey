#include<stdio.h>

int main() {
   char ch;
   int isdigit;
    // input a character ('a', '5', '#', 'A' )
    // 0 and 9 : digit 
    
    printf("Enter a character  : ");
    scanf("%c",&ch);
   
    isdigit = (ch >= '0') && (ch <= '9');
    printf("It is a digit  : %s\n", isdigit);
   
    
    return 0;
}