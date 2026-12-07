#include<stdio.h>

int main() {
    float num1, num2, num3, average;

    // input three numbers
    printf("Enter three numbers : ");
    scanf("%f %f %f", &num1, &num2, &num3);

    // calculate average 
    average = (num1 + num2 + num3) / 3;

    //print the result
    printf("the average is : %.2f \n", average);
    return 0;
}