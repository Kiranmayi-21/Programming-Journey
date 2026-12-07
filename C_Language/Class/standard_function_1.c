#include<stdio.h>
#include<string.h>

void printString(char arr[]);
int countLength(char arr[]);

int main() {
    char name[] = "KIRANMAYI";
    int length = strlen(name);
    printf("length is : %d", length);
    return 0;
}

int countLength(char arr[1]) {
    int count = 0;
    for(int i =0; arr[i] != '\0'; i++) {
        count++;
    }
    return count-1;
}