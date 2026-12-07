//this keyword

const student={
    name:"kiran",
    age:19,
    eng:70,
    maths:90,
    phy:75,
    getavg(){
        let avg=(this.eng+this.maths+this.phy)/3;
        console.log(avg)
    }
}

student.getavg();

//try and catch
console.log("hello");
console.log("hello");
try{
    console.log(a);
}catch(err){
    console.log("caught an error");
    console.log(err);
}
console.log("hello2");
console.log("hello2");

//arrow functions
  const sum=(a,b)=>{
    console.log(a+b);
  }

const cube=(n)=>{
    return n*n*n;
}
cube(5);

const pow=(a,b)=>{
    return a**b;
}

const hello =()=>{
    console.log("hello world");
}

//implicit return 
const mul=(a,b)=>a*b;

//settimeout    executes after specific time
console.log("hi there!...");
setTimeout(()=>{
    console.log("switzerland");
},2000);
console.log("welcome to");


//setInterval     executes repeatedly after fixed amount of time
let id=setInterval(()=>{
    console.log("apna college");
},2000);
console.log(id);
let id2=setInterval(()=>{
    console.log("shradha kapara");
},4000);
console.log(id2);



//this with arrow
const Student={
    name:"kiran",
    age:19,
    marks:95,
    prop:this,                          //global scope
    getName:function() {
        console.log(this);             
        return this.name;
    },
    getMarks:()=>{
        console.log(this);               //parents scope
        return this.marks;
    },
    getInfo1:function(){
        setTimeout(()=>{
            console.log(this);          //studnet
        },2000);
    },
    getInfo2:function(){
        setTimeout(function(){
            console.log(this);          //window
        },2000);
    },
};


//pq_1   square
const square=(n) => {return n*n;}
console.log(square(6));

//pq_2
let Id =setInterval(()=>{
    console.log("hello world");
},2000);
setTimeout(()=>{
    clearInterval(Id);
    console.log("clear interval ran");
},10000);


//pq_3
 const arrayaverage=(arr)=>{
    let total=0;
    for(let number of arr){
        total+=number;
    }
    return total/arr.length;
    
};
let arr=[1,2,3,4,5,6];
    console.log(arrayaverage(arr));

//pq_4
let num=6;
const isEven=(num)=>num%2==0;

//pq_5
const obj={
    message:"hello,world!",
    logmessage(){
        console.log(this.message);
    }
};
setTimeout(obj.logmessage,1000);

//pq_6
let length=4;
function callback(){
    console.log(this.length);
}
const object={
    length:5,
    method(callback){
        callback();
    },
};
object.method(callback,1,2);