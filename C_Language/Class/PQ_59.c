#include<stdio.h>
#include<string.h>


 typedef struct BankAccount {
    int accountNo;
    char name[100];
} acc;

int main() {
    acc acc1 = {123, "KIRAN"};
    acc acc2 = {124, "CHARAN"};
    acc acc3 = {125, "RAGHU"};

    printf("acc no = %d\n", acc1.accountNo);
    printf("name = %s\n", acc1.name);
    return 0;
}