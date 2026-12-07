#include<stdio.h>
#include<string.h>

// user defined 
struct student {
      int roll;
      float cgpa;
      char name[100];
}; 

int main() {
    struct student s1 = {1664, 7.9, "KIRAN"};
    printf("student roll = %d\n", s1.roll);

    struct student *ptr = &s1;
    printf("student.roll with ptr = %d\n", (*ptr).roll);
    printf("student->roll = %d\n", ptr->roll);
    printf("student->name = %d\n", ptr->name);
    printf("student->cgpa = %d\n", ptr->cgpa);
    return 0;
}