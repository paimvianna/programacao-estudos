export default function Senha(props){
    const nome = props.nome
    const situacao = props.situacao

return<>
    <h2>{nome}</h2>
    <p>{situacao}</p>

    {situacao !== "concluida" && 
        <button
        disabled={props.temAtendimento && situacao == "aguardando"} 
            onClick = {()=>props.onAtender(nome,situacao)}>{situacao == "aguardando" ? "Chamar":
                (situacao == "ematendimento" && "Concluir")}
        </button>
        }
    <hr />
</>
}