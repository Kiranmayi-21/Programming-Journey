#include<stdio.h>

float SquareArea(float side);
float CircleArea(float radius);
float RectangleArea(float length, float breadth);

int main() {
    float side = 2.0;
    float radius = 5.0;
    float length = 3.0;
    float breadth = 2.0;

    printf("area of square : %f \n", SquareArea(side));
    printf("area of circle : %f \n", CircleArea(radius));
    printf("area of rectangle : %f \n", RectangleArea(length,breadth));
    return 0;
}


float SquareArea(float side) {
    return side * side;
}

float CircleArea(float radius) {
    return 3.14 * radius * radius;
}

float RectangleArea(float length,float breadth) {
    return length * breadth;
}