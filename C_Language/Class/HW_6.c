#include<stdio.h>
#include<math.h>


int main() {
    int number, a , b, c, sum;

    
    printf("Enter a 3- digit number : ");
    scanf("%d", &number);

    //extract digits(hundreds, tens, units)
    a = number / 100;            //1 st digit
    b = (number / 10) % 10;       // 2nd digit
    c = number % 10;              // 3rd digit

    // calculate cube of each digit and sum
    sum = (a * a * a) + (b * b * b) + (c * c * c);

    if (sum == number) {
        printf("%d is an Armstrong number \n", number);
    } else {
          printf("%d is not an Armstrong number \n", number);
    }
    return 0;
}