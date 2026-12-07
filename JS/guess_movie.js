//fav movie
const favmovie="svsc";
let guess =prompt("enter movie name :");
while((guess!=favmovie) && (guess!="quit")) {
    guess=prompt("wrong guess pls try again ");
}

if(guess==favmovie) {
    console.log("congrats u guessed right!!");
}else{
    console.log("quit");
}