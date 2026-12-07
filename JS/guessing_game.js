const max=prompt("enter max number:");
console.log(max);
const random=Math.floor(Math.random()*max)+1;
console.log(random);
let guess=prompt("guess any number");
while(true){
    if(guess=="quit"){
        console.log("user quit");
        break;
    }
    if(guess==random){
        console.log("you atre right ! congrats .random number was ",random);
        break;
            }else if (guess<random){
            guess=prompt("your guess was too small");
        }else {
            guess=prompt("your guess was too high");
        }
    // }else {
    //     prompt("your guess was wrong try again");
    // }
}


