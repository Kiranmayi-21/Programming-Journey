#include<stdio.h>

int main() {
    int n;
    printf("enter number : ");
    scanf("%d \n", &n);

    int sum = 0;
    for(int i = 1; i<= n; i++) {
        sum = sum + i;  // sum += 1

    }
    printf("sum is %d \n",sum );


    for(int i = n; i >=1; i--) {
        printf("%d \n", i);
    }


    // int sum = 0;
    // for(int i = 1, j=n; i <=n && j>=1; i++, j--) {
    //     printf("%d \n",j);
    // }


    // int sum = 0;
    // for(int j =n; j>= 1; j--) {
    //     printf("%d \n", j);
    // }
    return 0;

}