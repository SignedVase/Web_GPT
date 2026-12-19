const inputsNota = document.querySelectorAll(".input-aval");


inputsNota.forEach(input => {
    const idPergunta = input.id.replace("aval_", "");
    const notaTela = document.getElementById(`nota_${idPergunta}`);

    function atualizarNota() {
        notaTela.value = input.value;
    }

    atualizarNota();

    input.addEventListener("input", atualizarNota);
});
