//loops in functions
function print_1to5(){              //fun def
    for(let i=1;i<=5;i++){
        console.log(i);
    }
}
print_1to5();         //function call


// if-else in functions
// function isAdult(){
//     let age=18;
//     if(age>=18){
//         console.log("you are an adult");
//     }else {
//         console.log("you are not an adult");
//     }
// }
// isAdult();

//pq_1
function printpoem(){
    console.log("i think i'll miss uh foreover");
    console.log("like the stars miss the sun in mrng sky!...")
}

printpoem();

//pq_2
function rolldice(){
    let ran=Math.floor(Math.random()*6)+1;
    console.log(ran);
}
rolldice();

//fun with arguments
function printname(name){
    console.log(name);
}
printname("kiranmayi");


function printinfo(name,age){
    console.log(`${name}'s age is ${age}`);
}
printinfo("kiran",19);
printinfo("charan",21);

function sum(a,b){
    console.log(a+b);
}
sum(2,3);

//pq_3   avg of 3 num
function avg(a,b,c){
    console.log((a+b+c)/3);
}

avg(3,4,5);

//pq_4  table print
function table(n){
    for(let i=n;i<=n*10;i+=n){
        console.log(i);
    }
}
table(3);

//return keyword = returns some value
function diff(a,b){
    return a-b;
}
console.log(diff(9,5));

function isAdult(){
    let age=18;
    if(age>=18){
        return "adult";
    }else {
       return "not an adult";
    }
}
console.log(isAdult(21));


//pq_5
function getsum(n){
    let sum=0;
    for(i=1;i<=n;i++){
        sum=sum+i;
    }
    return sum;
}


//pq_6 returns concatenation of all strings in an array
let str=["hi","hello","namasthe","adam","!"];
function concat(str){
    let result=" ";
    for(let i=0;i<String.length;i++){
        result+=str[i];
    }
    return result;
}
concat(str); 
