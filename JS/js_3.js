// strnmae.method

let msg="    hello    "    ;    //trim removes spaces from both ends 
msg.trim();

let password=prompt("set your password");
console.log(password.trim());

//strings are immutable in js
 let name ="kiran";
 Name=name.replace("k","m");
 console.log(Name);


 //upper case nd lower case
 let context="error";
 console.log(context.toUpperCase);
 console.log(context.toLowerCase);


 // str with arguments
// arg= some specific value assigning or passing  to a fun

function greet(name) {
    console.log(name);
}
greet("hello");

function add(a,b) {
    console.log(a+b)
} add("hello","", "kiranmayi");


//indexOf  =returns index of first occurence

let str="ilovetravelling";
str.indexOf("t");
str.indexOf("k");     //returns -1 if not found
str.indexOf("ing");
str.indexOf("travel");


//method chaining = method +method (move from left to right if more than one method is used)
let givenmsg="   hello    ";
newmsg=givenmsg.toUpperCase().trim();     //instead of seperate seperate method using 


// slicing == returning a part from original as a new string
let para="ilovetravelling";
para.slice(0);    //prints  from 0th index
para.slice(1,5)  // ignore first index and prints upto 5th index
para.slice(-num)  //para.slice(length-num)  para.slie(-5)  it means subracting from total length

//replace
let input="ilovetravelling";
input.slice("love", "do");
input.slice("i", "me");

//repeat no.of copies it prints
let find="y";
find.repeat(5);


//pq_1
let MSG="help!";
console.log(msg.trim(),toUpperCase());

//pq_2
let Name="ApnaCollege";
name.slice(4,9);
name.indexOf("na");
name.replace("apna" ,"our");

//pq_3
console.log(name.slice(4).replace("l","t"));

//array = linear collection of things
let student1="aman";
let student2="kiran";
let student3="charan";
let studnets=[Aman,kiran,charan];    //instead

let nums=[2,4,6,8];        //array visualization

let hername="shradha";
hername[0];
hername[2];
hername[7];
hername[9];
hername[1];


//creating arrays
let marks=[75,89,90];
let names=["aman","kiran","charan"];   //mixed array
let info=["aman" ,35, 9.5];
let newarr=[];         //empty array

info.length        //3
info[0]           //aman
info[0].length     //4
info[0][1]        //m

//arrays are mutable
let fruits=["orange","mango","pineapple"];
fruits[0]="banana";

let NAME="rohith";
NAME[0] ="m";


//array methods
let cars=["audi", "bmw","maruthi" ];
cars.push("toyota");    //add at end
cars.pop();                 //delete from end
cars.unshift("ferrari");     //add at start
cars.shift();   //delete at start 


//pq_4
let months=["jan","july","march","august"];
months.shift();
months.shift();
months.unshift("june","july");         //june july march august

//indexOf nd includes
let primary=["red","yellow","green"];
primary.indexOf("yellow");
primary.indexOf("pink");     // returns -1 not found
primary.indexOf("green");


//includes        = seraches for a value  whether it is there or not
primary.includes("red");        //returns true 
primary.includes("black");        //returns false


//concatenation (add two things)  nd reverse(REVERSES AN ARRAY)
let Primary=["red","yellow","green"];
let Secondary=["orange","banana","apple"];
Primary.concat(Secondary);
Secondary.concat(Primary);

Primary.reverse();


//splice  = changes original array
let colors=["red","orange","black","pink","blue"];
colors.splice(0);                             //removes elements from 0th index
colors.splice(2,4);                             //starting from 2nd index removes four elements
colors.splice(0,1,"grey","maroon");             //from 0th index removes 1 element and adds grey and maroon elements

//sorting == ascending/descending   in an alphabetical order or numerical order

let squares=[25,81,16,9,4,125,1,169];
squares.sort();          //(8) [1, 125, 16, 169, 25, 4, 81, 9]

let days=["monday","saturday","thursday","sunday"];
days.sort();                    //(4) ['monday', 'saturday', 'sunday', 'thursday']


//pq_5 
let week=["jan","july","march","august"];
week.splice(0,2,"july","june");

//pq_6     return js if it is reversed 
let lang=["c","c++","html","js","python","java","c#","sql"];
lang.reverse().indexOf("js");

//nested arrays
let results=[
    ["rahul",90,65],
    ["keerthi",80,35],
    ["jhansi",75,65],
]

//console.log(marks[0][0]);       rahul

//pq_8
let game=[
    ["x",null,"0"],
    [null,"x","0"],
    ["0",null,"x"]
]
//game[0][1]   null

//pq_8
let arr=[7,9,0,-2];
let n=3;
let ans=arr.slice(0,n);
console.log(ans);

//pq_9

let given=[7,9,0,-2];
let m=3;
let answ=given.slice(given.length-m);
console.log(answ);

//pq_10
let string="ApnaCollege";
let idx=3;
if(string[idx]==str[idx].toLowercase()) {
    console.log("character is lowercase")
}else {
    console.log("character is not lowercase");
}


//pq_11
let we=prompt("please enter anything");
if(str.length==0) {
    console.log("we is empty");
}else {
    console.log("we is not empty");
}


//pq_12
let strip=prompt("please enter a string ");
console.log(`original string=${strip}`);
console.log(`strip without spaces =${strip.trim()}`);


//pq_13
let ele=["hello","a",23,64,99,-6];
let item=64;
if(ele.indexOf (item)!=-1) {
    console.log("element exists in an array");
}else {
    console.log("elements dosnt exist in an array");
}
