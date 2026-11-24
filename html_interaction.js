const input_nota = document.getElementById("aval");
const nota_tela = document.getElementById("nota");
const formulario = document.getElementById("form");

function result(){
    nota_tela.value = input_nota.value
}

result();

formulario.addEventListener("submit", function(event) {
        event.preventDefault()
        console.log("Nota enviada:", nota_tela.value)
});

input_nota.addEventListener("input", result);
