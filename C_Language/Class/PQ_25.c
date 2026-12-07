#include<stdio.h>

void namaste();
void bonjour();

int main () {
printf("enter f for french & i for indian : ");
char ch;
scanf("%c", &ch);

if(ch == 'i') {
    namaste(); // calls the namaste function if user enters 'i'
} else {
    bonjour();  // calls the bonjour function otherwise (for 'f')
} 


// if(ch == 'i') {
//     namaste(); // calls the namaste function if user enters 'i'
// } else if (ch == 'f') {
//     bonjour();  // calls the bonjour function if user enters 'f'
// } else {
//     printf("not valid  \n");
   
return 0;
}

void namaste() {
    printf("Namaste \n");
}

void bonjour() {
    printf("Bonjour \n");
}

