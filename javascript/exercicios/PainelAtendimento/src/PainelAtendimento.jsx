import { useState } from "react"
import Senha from "./Senha"

export default function PainelAtendimento(props){
    const senhas = props.senhas
    const fichaObj = senhas.map((ficha, index) => {return {key: index, nome:ficha, situacao: "aguardando"}})
    console.log(senhas, fichaObj)
    const [listaSenhas, setListaSenhas] = useState(fichaObj)

    function Atender(nome, situacao){
        if(situacao == "aguardando"){
            setListaSenhas(listaSenhas.map((ficha)=> ficha.nome == nome 
            ? {...ficha, situacao:"ematendimento"}: ficha))
        }else if (situacao == "ematendimento"){
            setListaSenhas(listaSenhas.map((ficha)=> ficha.nome == nome 
            ? {...ficha, situacao:"concluida"}: ficha))
        }
    }
    const concluidos = listaSenhas.filter((senha)=> senha.situacao == "concluida").length
    const atendimento = listaSenhas.filter((senha)=> senha.situacao == "ematendimento")
    const temAtendimento = (atendimento.length > 0)

    return<>
    <h1>Painel de Atendimento.</h1>
    <p>Atendimentos concluídos: {concluidos} de {listaSenhas.length}</p>
    {listaSenhas.length == concluidos ?<p>Todos os atendimentos foram concluídos!</p>:
        (atendimento.length == 0?<p>Nenhuma senha em atendimento no momento.</p>:
            <p>Senha em atendimento: {atendimento[0].nome}</p>) 
    }
    <hr />
    {listaSenhas.map((senha) => <Senha onAtender={Atender} 
       temAtendimento={temAtendimento} key = {senha.key} nome={senha.nome} situacao={senha.situacao}/>)}
    </>
}