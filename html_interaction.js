const input_nota = document.getElementById("aval");
const nota_tela = document.getElementById("nota");
const formulario = document.getElementById("form");
const confirm = document.getElementById("r_envio");

function result(){
    nota_tela.value = input_nota.value
}

result();

formulario.addEventListener("submit", function(event) {
        event.preventDefault()
        confirm.textContent = `Nota registrada: ${nota_tela.value}. Porém o envio não foi realizado ainda. WIP.`;
        console.log(`Nota enviada: ${nota_tela.value}`)
});

input_nota.addEventListener("input", result);

