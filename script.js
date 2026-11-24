function media(valores) {
    
    
    if (Array.isArray(valores)){

        let md = null;

        if (valores.length > 0){
            
            if (valores.every(
                (item) => typeof item === 'number' &&
                Number.isFinite(item)
            )
                ) {
                    let soma = 0;
                    for (const valor of valores) {
                        soma += valor;
                    }
                    md = soma / valores.length;
                }

            else{
                throw new TypeError('O argumento deve ser um array com apenas números válidos.');
                }
                
        }

        return md;
    }

    throw new TypeError('O argumento deve ser um array.');
    
}


const input_nota = document.getElementById("aval");
const nota_tela = document.getElementById("nota");
const formulario = document.getElementById("form");

function result(){
    nota_tela.value = input_nota.value
}

result();

formulario.addEventListener("submit", function(event) {
        event.preventDefault()
        console.log(nota_tela.value)
});

input_nota.addEventListener("input", result);
