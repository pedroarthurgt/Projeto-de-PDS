let nome=document.getElementById("divNome");
nome.style.visibility="hidden";
nome.style.display = "none";
celula.setAttribute("required", "")
celula.required=true

function checkMarcar() {
    let celula = document.getElementById("divCelula");
    let nome = document.getElementById("divNome");

    if (document.getElementById("novaCelula").checked) {
        celula.style.visibility="hidden";
        nome.style.visibility="visible";
        celula.style.display = "none";
        nome.style.display = "block";
        nome.setAttribute("required", "");
        nome.required=true;
        celula.removeAttribute("required");
    } else {
        celula.style.visibility="visible";
        nome.style.visibility="hidden";
        celula.style.display = "block";
        nome.style.display="none";
        nome.removeAttribute("required");
        celula.setAttribute("required", "");
        celula.required=true;
    }
}