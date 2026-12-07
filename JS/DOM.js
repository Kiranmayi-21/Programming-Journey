// let smallImages=document.getElementsByClassName("oldImg");
// for(let i=0; i<smallImages.length; i++){
//     smallImages[i].src="spider-man-protector-gu-1280x1024.jpg";
//     console.log(`value of image no. ${i} is changed.`)
// }

console.dir(document.querySelector(".box"));
console.dir(document.querySelector("#description"));
console.dir(document.querySelector("h1"));

console.dir(document.querySelectorAll("a"));

console.dir(document.querySelector("div a"));


// let para=document.querySelector('p');
// para.innerText;      //visible
// para.innerHTML;
// para.textContent;    //hidden


let links=document.querySelectorAll(".box a");

// for of loops

for(link of links){
    link.style.color="pink";
}

// for(let i=0; i<links.length; i++){
//     links[i].style.color="pink";            //for loops
// }