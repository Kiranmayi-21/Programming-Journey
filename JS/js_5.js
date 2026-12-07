//obj literals     order may change

let student ={
    name:"kiran",
    age:19,
    marks:95,
};

//in array format      order dosnt change
let student2=["shradha",19,95];


const item={
    price:100.99,
    discount:50,
    colors:["red","pink"],
};

//thread/twitter post
const post={
    username:"@kiran",
    content:"day in vizag",
    likes:1000,
    reposts:90,
    tags:["@kiran","@vizag"],

};


//get values     to get specific values 
let stu={
    name:"charan",
    age:21,
    marks:97,
};                                          //stu["name"] = charan  or stu.name

// conversion in get values always in strings

const obj ={
    1:"a",
    2:"b",
    true:"c",
    null:"d",
    undefined:"e",
};


//add/delete value
const Student={
    name:"karan",
    age:19,
    marks:40,
    place:nrpt,
};

//Student.name="charan" 
//delete Student.marks;


// nested objects
 const classInfo={
    aman:{
        grade:"a+",
        city:"delhi",
    },
    jhansi:{
        grade:"f",
        city:"palamur",
    },
    shalini:{
        garde:"B",
        city:"hyd",
    },
 };

 //array of objects
 const ClassInfo=[
    {name:"aman",
        grade:"a+",
        city:"delhi",
    },

    {name:"jhansi",
        grade:"f",
        city:"palamur",
    },
    {name:"shalini",
        garde:"B",
        city:"hyd",
    },
];


//math obj
Math.abs(n)             // gives absolute value
Math.pow(a,b)        //a**b
Math.floor(n)       //round off value
Math.ceil(n)        // greatest (>)
Math.random()


//generate random integer
let num=Math.random();
num=num*10;
num=Math.floor(num);
num=num+1;

// or just simply Math.floor(Math.random()*10)+1;


//pq_1     random num b/w 1 nd 100
let Num=Math.random();
Num=Num*100;
Num=Math.floor(Num);
Num=Num+1;

//pq_2     random num b/w 1 and 5
let NUM=Math.random();
NUM=NUM*5;
NUM=Math.floor(NUM);
NUM=NUM+1;                      //OR SIMPLY Math.floor(Math.random()*5)+1;

//pq_3   num b/w 21 and 25
Math.floor(Math.random()*5)+21;

//pq_4
let dice=Math.floor(Math.random()*6)+1;
console.log(dice);

//pq_5
let car={
    name:"audi",
    model:"9839",
    color:"maroon",
}
// console.log(car.name);

//pq_6
let Obj={
    name:"raghu",
    age:51,
    city:"nrpt",
}

//Obj.city="hyd";


