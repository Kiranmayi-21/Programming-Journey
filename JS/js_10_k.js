// let btn=document.querySelector("button");


// btn.addEventListener("click",function(event){
//     console.log(event);
//     console.log("button clicked");
// });                                //single click=pointevent


// btn.addEventListener("dblclick",function(event){
//     console.log(event);
//     console.log("button clicked");
//                                          //double click=mouse event
// });



// let inp=document.querySelector("input");

// inp.addEventListener("keydown",function(event){
//     console.log("key= ",event.key);
//     console.log("code = ",event.code);
//     console.log("key was pressed");
// });


// let inp=document.querySelector("input");

// inp.addEventListener("keyup",function(){
//     console.log("key was released");
// });


let inp=document.querySelector("input");

inp.addEventListener("keydown",function(event){
    console.log("code = ",event.code);            //arrowup,down,left,right
    if(event.code=="ArrowUp"){
        console.log("character moves forward");
    } else if(event.code=="ArrowDown"){
        console.log("character moves backward");
    } else if(event.code=="ArrowLeft"){
        console.log("character moves left");
    } else if(event.code=="ArrowRight"){
        console.log("character moves right");
    } else{
        console.log("unknown arrow key pressed");
    }
});
    

//form events


// let form=document.querySelector("form");
//  form.addEventListener("submit",function(event){
//     event.preventDefault();
//     // console.log("form submitted");
//     alert("form submitted");
//  });


//extracting form data

// let form=document.querySelector("form");
//  form.addEventListener("submit",function(event){
//     event.preventDefault();
   
//     let inp=document.querySelector("input");
//     console.dir(inp);
//     // console.log(inp.innerText);
//     console.log(inp.value);
//  });




// let form=document.querySelector("form");
//  form.addEventListener("submit",function(event){
//     event.preventDefault();
   
//     let user=document.querySelector("#user");
//     let password=document.querySelector("#password");

   
//     console.log(user.value);
//       console.log(password.value);

//     alert(`Hi ${user.value}, your password is set to ${password.value}`);
//  });


// let form=document.querySelector("form");
//  form.addEventListener("submit",function(event){
//     event.preventDefault();
//     console.dir(form);
//  let user=this.element[0];   //form.element[0]
//   let password=this.element[1];

   
//     console.log(user.value);
//    console.log(password.value);

//  alert(`Hi ${user.value}, your password is set to ${password.value}`);


//  });


let form=document.querySelector("form");
 form.addEventListener("submit",function(event){
    event.preventDefault();
 });

let user=document.querySelector("#user");
user.addEventListener("change",function() {
    console.log("input changed");
    console.log("final value=",this.value);
});