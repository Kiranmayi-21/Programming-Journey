#include<stdio.h>
#include<string.h>

// user defined 
struct student {
      int roll;
      float cgpa;
      char name[100];
}; 

void printInfo(struct student s1);

int main() {
    struct student s1 = {1664, 7.9, "KIRAN"};
    printInfo(s1);

    // struct student *ptr = &s1;
    // printf("student.roll with ptr = %d\n", (*ptr).roll);
    // printf("student->roll = %d\n", ptr->roll);
    // printf("student->name = %d\n", ptr->name);
    // printf("student->cgpa = %d\n", ptr->cgpa);

     printf("student.roll = %d\n", s1.roll); 
    return 0;
}

void printInfo(struct student s1) {
    printf("student information : \n");
    printf("student.roll = %d\n", s1.roll);
    printf("student.name = %d\n", s1.name);
    printf("student.cgpa = %d\n", s1.cgpa);

    s1.roll = 1660;
}
