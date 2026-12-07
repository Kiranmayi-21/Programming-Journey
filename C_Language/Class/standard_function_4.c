#include<stdio.h>
#include<string.h>

void printString(char arr[]);
int countLength(char arr[]);

int main() {
    // char firstStr[] = "Apple";
    // char secStr[] = "Banana";
    // // printf("%d \n", strcmp(firstStr, secStr))
    // printf("%d \n", strcmp(secStr, firstStr));

    // char firstStr[] = "HHHA";
    // char secStr[] = "HHHB";
    // printf("%d \n", strcmp(firstStr, secStr));


    char firstStr[] = "HHH";
    char secStr[] = "HHH";
    printf("%d \n", strcmp(firstStr, secStr));

    return 0;
}