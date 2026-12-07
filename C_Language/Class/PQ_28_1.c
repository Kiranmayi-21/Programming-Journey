#include<stdio.h>

 float SquareArea(float side) {
    return side * side;
}

float CircleArea(float rad) {
    return 3.14 * rad * rad;
}
   float RectangleArea(float length, float breadth) {
    return length * breadth;
   }


int main() {
  
    float radius = 3.0;
     float side = 4.0;
    float length = 5.0; float breadth = 2.0;

    printf("Area of Square = %f \n",SquareArea(side) );
    printf("Area of Circle = %f \n", CircleArea(radius));
    printf("Area of Rectangle = %f \n", RectangleArea(length,breadth));
 
 return 0;
    
}

    
    
    
    