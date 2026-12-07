#include<stdio.h>
#include<string.h>

int main() {
    FILE *fptr;
    fptr = fopen("Student.txt", "w");
   
    char name[100];
    int age;
    float cgpa;

    printf("enter name : ");
    scanf("%s", name);
    printf("age : ");
    scanf("%s", &age);
     printf("cgpa : ");
    scanf("%s", &cgpa);
   
    fprintf(fptr, " student name : %s\n", name);
    fprintf(fptr, " student age : %d\n", age);
    fprintf(fptr, " student cgpa : %f", cgpa);
    
    
    fclose(fptr);
    return 0;
}
