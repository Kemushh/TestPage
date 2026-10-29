const heading = document.getElementById("waos");

const usersCount = parseInt(str, prompt("Cantidad de personas"));

let users;

for (let i = 0; i < usersCount; i++) {
    print(i)
    users = prompt(`Monto persona ${i+1}`);
    total += users[i];

}


prompt(total)