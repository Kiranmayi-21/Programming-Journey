let para=document.createElement("p");
para.innerText="Hey, I'm Red!!";
document.querySelector('body').append(para);

para.classList.add("red");


// let heading=document.createElement("h3");
// heading.innerText="Hey, I'm a blue h3!!";
// document.querySelector('body').append(heading);
// heading.classList.add("blue");


let div=document.createElement("div");
let h1=document.createElement("h1");
let para1=document.createElement("p");

h1.innerText="Hey, I'm in a div!!";
para1.innerText="ME TOO!!";

div.appendChild(h1);
div.appendChild(para1);

document.querySelector('body').append(div);
div.classList.add("div");



let button=document.createElement("button");
let input=document.createElement("input");
button.innerText="Click me!";
document.querySelector('body').append(button);
document.querySelector('body').append(input);

input.setAttribute("placeholder","username");
button.setAttribute("id","btn");

let button=document.querySelector("#btn");
btn.classList.add("btnStyle");

let heading=document.createElement("h1");
heading.innerText="DOM PRACTICE";
heading.classList.add("heading");
document.body.append(heading);


let p=document.createElement("p");
p.innerHTML="ApnaCollege <b>Delta</b> Practice";
document.querySelector('body').append(p);


