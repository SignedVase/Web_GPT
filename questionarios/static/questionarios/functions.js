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

