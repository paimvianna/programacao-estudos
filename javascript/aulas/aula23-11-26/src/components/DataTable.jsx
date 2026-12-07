const DataTable = ({dados, erros, carregando, filtros, handleFiltro}) =>{
    console.log("teste" + dados);
    return(
        <table border={1}>
            <thead >
                <tr>
                    <th>ID </th>
                    <th>NOME</th>
                    <th>CARGO</th>
                    <th>
                        DATA NASCIMENTO
                    </th>
                    <th>
                        DATA ADMISSÃO
                    </th>
                    <th>
                        DATA DEMISSÃO
                    </th>
                    <th>
                        CPF
                    </th>
                    <th>
                        SALARIO
                    </th>
                </tr>
                <tr>
                    <th>
                        <input name="id"
                         type="text" 
                         placeholder="filtro..."
                         value={filtros["id"]}
                         onChange={handleFiltro}
                         />
                    </th>
                    <th>
                        <input name="nome"
                         type="text" 
                         placeholder="filtro..."
                         value={filtros["nome"]}
                         onChange={handleFiltro}
                         />
                    </th>
                     <th>
                        <input name="cargo"
                         type="text" 
                         placeholder="filtro..."
                         value={filtros["cargo"]}
                         onChange={handleFiltro}
                         />
                    </th>
                     <th>
                        <input name="dataNascimento"
                         type="text" 
                         placeholder="filtro..."
                         value={filtros["dataNascimento"]}
                         onChange={handleFiltro}
                         />
                    </th>
                    <th></th>
                    <th></th>
                    <th></th>
                    <th>
                        <input name="salarioMin"
                         type="number" 
                         placeholder="filtro..."
                         value={filtros["salarioMin"]}
                         onChange={handleFiltro}
                         />
                         <input name="salarioMax"
                         type="number" 
                         placeholder="filtro..."
                         value={filtros["salarioMax"]}
                         onChange={handleFiltro}
                         />
                        
                    </th>                           
                </tr>
            </thead>
            <tbody>
                {carregando && erros &&(
                    <tr>
                        <td coldSpan ={8}>Carregando dados ... </td>
                    </tr>
                )}
                {!carregando && dados.map(
                    (funcionario)=>(
                        <tr key={funcionario.id}>
                            <td>{funcionario.id}</td>
                            <td>{funcionario.nome}</td>
                            <td>{funcionario.cargo}</td>
                            <td>{funcionario.dataNascimento}</td>
                            <td>{funcionario.dataAdmissao}</td>
                            <td>{funcionario.dataDemissao}</td>
                            <td>{funcionario.cpf}</td>
                            <td>{funcionario.salario}</td>
                        </tr>
                )
                )}
            </tbody>
        </table>
    )
}
export default DataTable;