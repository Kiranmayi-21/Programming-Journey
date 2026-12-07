#include<stdio.h>

int main() {

//  && condition(if any one of them is false)
    printf("%d \n", 4>3 && 5>2 );
    printf("%d \n", 4>3 && 2>5);

    // || condition(if any of them is true)
    printf("%d \n", 4>3 || 5>2 );
    printf("%d \n", 5>2 || 3>4);
    printf("%d \n", 3>5 || 2>6);

    // ! condition(alter it)
    printf("%d \n", !(  (5>1)  &&  (3>1)) ); 
    printf("%d \n", !(5>1) );
    printf("%d \n",  ! ( (2>4) && (3>4)));
     
    return 0;
}