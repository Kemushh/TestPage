

let canva = document.getElementById("canva1");
let ctx = canva.getContext("2d");

let x = 60;
let y = 60;

let sentidoX = 1;
let sentidoY = 1;

let lf = 5;
let lc = 5;

let bool = false;

setInterval(() => {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, canva.width, canva.height)

    x = x - sentidoX;

    if (x == ctx.width-5)
    {
        
    } 
    
    
    
    ctx.fillStyle = "red";
    ctx.fillRect(x, y, lf, lc);
        
    
}, 33);
