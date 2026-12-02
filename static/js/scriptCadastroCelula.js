let nome=document.getElementById("divNome");
nome.style.visibility="hidden";

function checkMarcar() {
    let celula = document.getElementById("divCelula");
    let nome = document.getElementById("divNome");

    if (document.getElementById("novaCelula").checked) {
        celula.style.visibility="hidden";
        nome.style.visibility="visible";
    } else {
        celula.style.visibility="visible";
        nome.style.visibility="hidden";
    }
}