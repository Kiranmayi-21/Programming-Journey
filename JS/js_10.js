// let btn=document.querySelector("button");
// console.dir(btn);
// btn.onclick=function(){
//     console.log("button was clicked");
// };                                                for one button


//for multiple buttons        onmouseenter

// let btns=document.querySelectorAll("button");
// for(btn of btns){
//     // btn.onclick=sayHello;
//     // btn.onmouseenter=function(){
//     //     console.log("you entered a button");
//     // }
//     // console.log(btn);
//     btn.addEventListener("click",sayHello);
//     btn.addEventListener("click",WELCOME);
// //     btn.addEventListener("dblclick",function(){
// //     console.log("double clicked me");
// // })
// }
// function sayHello(){
//     alert("Hello");
// }

// function WELCOME(){
//     alert("WELCOME");
// }


// //event lsiteners


// let p=document.querySelector("p");
// p.addEventListener("click",function(){
//     console.log("parah was clicked");
// });

// let box=document.querySelector(".box");
// box.addEventListener("mousemove",function(){
//     console.log("mouse is moving inside the box");
// });


// //this in event listeners


// let btn=document.querySelector("button");

// btn.addEventListener("click",function(){
//     console.dir(this.innerText);
//     this.style.backgroundColor="purple";
// }); 


let btn=document.querySelector("button");
let p=document.querySelector("p");
let h1=document.querySelector("h1");
let h3=document.querySelector("h3");


function changeColor(){
    console.dir(this.innerText);
    this.style.backgroundColor="purple";
}


//instead of writing the same code for all the elements we can write a function and call it in all the event listeners

// btn.addEventListener("click",function(){
//     console.dir(this.innerText);
//     this.style.backgroundColor="purple";
// }); 


// p.addEventListener("click",function(){
//     console.dir(this.innerText);
//     this.style.backgroundColor="purple";
// }); 

// h1.addEventListener("click",function(){
//     console.dir(this.innerText);
//     this.style.backgroundColor="purple";
// }); 

// h3.addEventListener("click",function(){
//     console.dir(this.innerText);
//     this.style.backgroundColor="purple";
// }); 


btn.addEventListener("click",changeColor);


p.addEventListener("click",changeColor); 

h1.addEventListener("click",changeColor); 

h3.addEventListener("click",changeColor); 


