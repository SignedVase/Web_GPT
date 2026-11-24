const input_nota = document.getElementById("aval");
const nota_tela = document.getElementById("nota");
const formulario = document.getElementById("form");
const conf_submit = document.getElementById("r_envio");

function result(){
    nota_tela.value = input_nota.value
}

result();

formulario.addEventListener("submit", function(event) {
        event.preventDefault()
        conf_submit.textContent = `Nota ${nota_tela.value} selecionada. Esta é uma simulação; nenhuma avaliação foi enviada ou salva.`;
        console.log(`Nota ${nota_tela.value} selecionada. Esta é uma simulação; nenhuma avaliação foi enviada ou salva.`)
});

input_nota.addEventListener("input", result);

