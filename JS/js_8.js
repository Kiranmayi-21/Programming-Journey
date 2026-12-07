//array emthods
//foreach         to access individual prop

let student=[
    {
        name:"kiran",
        age:19,
    },
    {
        name:"charan",
        age:21,
    },
    {
        name:"pooja",
        age:17,
    },
];
student.forEach((student)=>{
    console.log(student.age);
});


//map               creates new array by changing elements

let nums=[];
let result=nums.map(nums>=nums*2);
console.log(result);

//filter            selects the only elements which satisfies condition

let Nums=[2,4,1,5,6,2,7,8,9];
let even=Nums.filter((Nums)>=(Nums%2==0));                              //[2,4,6,8]


//every                 if all true then true, else false

[1,2,3,4,5,6].every((el)=>(el%2==0));          //[2,4,6]



//some                atleast one true then true,else false

[2,1,3,4,6].every((el)=>(el%2==0));       //true


//reduce                    reduces array to single value
let arr=[10,20,30,40];
let Result=arr.reduce((sum,arr)=>{
    sum+arr
},0);
console.log(Result);



//reduce->>>> finding max in an array
let Arr=[1,4,2,5,6,7,2,9,2];
let max=1;
for(let i=0;i<arr.length;i++){
    if(max<arr[i]){
        max=arr[i];
    }
}
console.log(max);



//pq_1
let mul=[10,20,30,40];
let ans=mul.every((el)=>el%10==0);
console.log(ans);


//pq_2
let Num=[10,20,30,40];
let min=Num.reduce((min,el)=>{
    if(min<el){
        return min;
    }else{
        return el;
    }
});
console.log(min);


//default parameters
function sum(a,b=2){
    return a+b;
}
sum(2,3);


//spread
let array=[1,2,3,4,5];
Math.min(...arr);                           //1
console.log(...arr);                        //1 2 3 4 5
console.log(..."apnacollege");              // a p n a c o l l e g e

//spread with arrays
let Student={
    name:"charan",
    age:21
};
let copy={...Student};
console.log(copy);                //{name:"charan",age:21}


let chars=[..."hello"];          //['h','e','l','l','o']


let Odd=[1,3,5,7];
let Even=[2,4,6,8];
let num=[...Even,...Odd];       //[2,4,6,8,1,3,5,7]



//spread with strings
let name="kiran";
console.log([...name]);           //['k','i','r','a','n']

let data={
    email:"gkiranmayi297@gmail.com",
    password:'abcd'
};
let datacopy={...data,id:123};

//{email:"gkiranmayi297@gmail.com",password:"abcd",id;123}



let given=[1,2,3,4,5];        //array
let obj1={...given};            //key:value
let obj2={..."hello"};


//output: obj1 {0:1,1:2,2:3,3:4,4:5}
//obj2 {0:h,1:e,2:l,3:l,4:o}


//rest(...)

function sum(...args){
    for(let i=0;i<args.length;i++){
        console.log("you gave us : ",args[i]);
    }
}


function sum(...args){
    return args.reduce((sum,el)=>sum+el);
}
sum(1,2,3,4)


function min(...args){
    return args.reduce((min))
}






