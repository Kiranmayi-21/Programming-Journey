//for loops 
for(i=1;i<=5;i++) {                     //initialization;condition;updation
    console.log(i);
}

for(i=10;i>=1;i-=3) {
    console.log(i);
}


//print odd num from 1 to 15
for(i=1;i<=15;i+=2){
    console.log(i);
}

//in backwards 
for(i=15;i>=1;i-=2) {
    console.log(i);
}

//all even num (2 to 10)
for(i=2;i<=10;i+=2) {
    console.log(i);
}

//in backwards
for(i=10;i>=2;i-=2) {
    console.log(i);
}

//infinite loops
for(i=1;i>=1;i++) {
    console.log(i);
}
for(i=1;i<=5;i--){
    console.log(i);
}
for(i=1; ; i++){
    console.log(i);                   //given starting and ending but not condition so it loops infinitely
}

// 5 table

for(i=5;i<=50;i+=5){
    console.log(i);
}


//any table
let n=prompt("enter n num:");
for(i=n;i<=n*10;i+=n) {
    console.log(i);
}

//nested loops
for (let student = 1; student <= 3; student++) {
    for (let subject = 1; subject <= 2; subject++) {
        console.log("Student:", student, "Subject:", subject);
    }
}

// Student: 1 Subject: 1
// Student: 1 Subject: 2
// Student: 2 Subject: 1
// Student: 2 Subject: 2
// Student: 3 Subject: 1
// Student: 3 Subject: 2


for(let i=1;i<=3;i++) {
    for(let j=1;j<=3;j++) {
        console.log(j);
    }
}

//while loops

// let i=1;
// while (i<=5) {
//     console.log(i);
//     i++;
// }


// //break 
// let i=1;
// while (i<=5) {
//     if(i==3){
//         break;
//     }
//     console.log(i);
//     i++;
// }


//loops with arrays
let fruits=["apple","banana","litchi","orange","mango"];
for(i=0;i<fruits.length;i++) {
    console.log(i,fruits[i]);
}

//in backwards
for(let i=fruits.length-1;i>=0;i--) {
    console.log(i,fruits[i]);
}


//nested arrays with nested loops
let heroes =[["ironman","spiderman","thor"],
["suoerman","wonder woman","flash"]];
for(let i=0; i<heroes.length;i++) {
    console.log(`list #${i}`);
    for(let j=0;j<heroes[i].length;j++) {
        console.log(heroes[i][j]);
    }
}

let students=[["aman",95],["shradha",94.4],["karan",100]];
for(let i=0;i<student.length;i++) {
    for(let j=0;j<student[i].length;j++){
        console.log(student[i][j]);
    }
}