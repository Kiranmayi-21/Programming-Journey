console.log("Hello world introducing kiran as an intern in microsoft");

a=10;
b=5;
console.log("sum is : ",a+b);

//   to comment out use 
/* AND THIS */

let pencilprice = 10;
let penprice= 5;
console.log("total price:",pencilprice+penprice, "rupees");

// let output="the total price is :" + (pencilprice+penprice) + "rupees";
//console.log(output);

// let output=` the total price is : ${pencilprice} + ${penprice} rupees`;




//conditional statements  
//if statements
 
let Agee=14;
if (Agee>=18) {
    console.log("you are eligible to vote");
} else {
    console.log("you cannot vote");
}



//pq_1 = traffic lights      

let color="yellow";
if(color=="red") {
    console.log("stop");
}
if(color=="green") {
    console.log("go");
}
if(color=="yellow") {
    console.log("wait");
}


//else if statements

let marks=75;
if(marks>=90) {
    console.log("grade A");
}else if(marks>=80) {
    console.log("grade B");
}else if(marks>=70 && marks<=50 ) {
    console.log("grade C");
}else if(marks< 50) {
    console.log("fail");
}



//else statement    if-else

let switchstatement ="on";
if(switchstatement=="on") {
    console.log("successfully switch is on");
}else{
    console.log("switch is off");
}

//pq_2 = cal prices
let size="XL";
if (size=='S') {
    console.log("price is 50");
}else if(size=="M") {
    console.log("price is 100");
}else if(size=='L') {
    console.log("price is 200");
}else{
    console.log("price is 250");
}


// nested if-elif 
let Marks= 80;
if (Marks>=30) {
    if(Marks>=80){
        console.log("o grade");
    }else{
        console.log("a grade");
    }
}else{
    console.log("fail");
}


// logical operators 
// and   both should be true 
let subMarks=80;
if(subMarks>=33 && subMarks >=80) {
    console.log("eligible for next level");
}

// or   atleast one should be true
let age = 20;

console.log(age < 18 || age > 18);


//pq_3    good string
let str = "apple";
if (str[0] === 'a' && (str.length > 3)) {
    console.log("good string");
}else {
    console.log("not a good string");
}


//pq_5  output prediction

let num=12;
if((num%3===0) && ((num+1===15)|| (num-1===11))) {
    console.log("safe");
}else{
    console.log("not safe");
}


//truth AND falsy
if(true) {
    console.log("true");
}else {                                                         // only true prints 
    console.log("false");
}



//switch statements

let Color="red";
switch(Color) {
    case "red":
        console.log("stop");
        break;
    case "green":
        console.log("go");
        break;
    case "yellow":
        console.log("wait");
        break;
    default:
        console.log("invalid color");
        
}


// WEEKDAYS SWITCH STATEMENT
let day="monday";
switch(day) {
    case "sunday":
        console.log("today is sunday");
        break;
    case "monday":
        console.log("today is monday");
        break;
    case "tuesday":
        console.log("today is tuesday");
        break;
    case "wednesday":
        console.log("today is wednesday");
        break;
    case "thursday":
        console.log("today is thursday");
        break;
    case "friday":
        console.log("today is friday");
        break;
    case "saturday":
        console.log("today is saturday");
        break;
    default:
        console.log("invalid day");
}

//alert nd prompt
alert("something went wrong pls try again");
console.log("this is a simple log");
console.error("this is an error log");    // shows in red color in console
console.warn("this is a warning log");     //shows in yellow color in console


//prompt 
prompt("enter your fav movie name as a password: ");

let firstname=prompt("enter your firstname:");
let secondname=prompt("enter your secondname:");
// console.log("WELCOME"+ firstname+ "" +secondname, "!" );
let msg="welcome"+firstname+""+secondname+"!";
alert(msg);