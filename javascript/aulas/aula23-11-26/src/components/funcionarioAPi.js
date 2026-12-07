import axios from "axios";

export const buscarDados = async (url,filtros)=>{

    Object.entries(filtros).forEach(([campo,valor])=>{
        if(valor ==="") return;
        if(campo === "nome"){
            url.searchParams.set("nome_contains",valor)
        }else if (campo == "id"){
            url.searchParams.set("id_contains", valor)
        }else if (campo == "cargo"){
            url.searchParams.set("cargo_contains", valor)
        }else if (campo == "dataNascimento"){
            url.searchParams.set("dataNascimento_contains", valor.replace(/\D/g,""))
        }else if (campo == "salarioMin"){
            url.searchParams.set("salario_gte", valor)
        }else if (campo == "salarioMax"){
            url.searchParams.set("salario_lte", valor)
        }
    }
);
    

    
    return await axios
    .get(url.toString())
    .then((response)=>response.data);
}