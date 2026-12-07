// function hello() {
//     console.log("hello")
// }

// hello();

// function printName(){
//     console.log("apna college");
//     console.log("kiran")
// }

// printName();

// function print1to5(){
//     for(let i=1; i<=5; i++) {
//         console.log(i);
//     }
// }
// print1to5();


// function isAdult(){
//     let age=18;
//     if(age>=18){
//         console.log('adult');
//     }else{
//         console.log('not an adult');
//     }
// }

// isAdult();

// function printPoem() {
//     console.log("I think I'll MISS U foreover");
//     console.log("like the stars miss the sun in the morning sky!..");
// }

// printPoem();


// function rollDice() {
//     let rand=Math.floor(Math.random()*6)+1;
//     console.log(rand);
// }

// rollDice();
// rollDice();
// rollDice();
// rollDice();
// rollDice();
// rollDice();
// rollDice();
// rollDice();

// function with arguments


// function printName(name) {
//     console.log(name);
// }

// printName("kiran");

// function printInfo(name,age) {
//     console.log(`${name}'s age is ${age}.`);
// }

// printInfo("kiran", 18);
// printInfo("charan", 21);
// printInfo("pooja");


// function sum(a,b) {
//     console.log(a+b);
// }

// sum(9,1);
// sum(20,20);


// function avg(a,b,c) {
//     let avg=(a+b+c)/3;
//     console.log(avg);
// }

// avg(9,1,5);

// // PQ_4

function printTable(n) {
    for(let i=n; i<=n*10;i+=n) {
        console.log(i);
    }
}
printTable(10);

// Return keyword
function sum(a,b) {
    return a+b;
}
sum(1,2); 

// function sum(a,b) {
//     return sum(sum(1,2),3);
// }
function isAdult(age) {
    if(age>=18){                         //RETURN KEYWORD
        return "adult";
    }else {
        return "not an adult";
    }
}

isAdult(13);


//PQ_5

function getsum(n){
    let sum=0;
    for(let i=1;i<=n;i++) {
        sum=sum+i;
    }

    return sum;
}

// PQ_6

let str=['hi','hello','bye','!'];
function concat(str) {
    let result='';
    for(let i=0;i<str.length; i++){
        result+=str[i];
    }
    return result;
}

concat(str);


// PQ_7 

let greet='hello';
function changeGreet() {
    let greet='namaste';
    console.log(greet);
    function innerChangeGreet() {
        console.log(greet);
    }
    innerChangeGreet();
}
console.log(greet);
changeGreet();
// innerChangeGreet();  



// function expression
// example 1
const sum=function(a,b) {
    return a+b;
}

sum(2,8);

// example 2
let hello=function() {
    console.log("hello");
}
hello=function() {
    console.log("namaste");
}

