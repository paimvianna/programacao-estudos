import { useEffect } from 'react';
import { useState } from 'react'
import { buscarDados } from './components/funcionarioAPi';
import DataTable from "./components/DataTable"

const baseURL = "http://localhost:3000"
const pathURL = "/funcionarios"

const iniciaisFiltro = {
  id:"",
  nome: "",
  cargo:"",
  dataNascimento:"",
  salarioMin:"",
  salarioMax:"",

};

function App() {
  const[funcionarios,setFuncionarios]=useState([])
  const[erros, setErros]=useState("");
  const[carregando, setCarregando]=useState(true)
  const[count, setCount]=useState(0);
  const[filtros, setFiltros]=useState(iniciaisFiltro)

  const url = new URL(pathURL, baseURL);
  console.log(url.toString());

  useEffect(()=>{

    let requestAtual = true;
    setCarregando(true);
    buscarDados(url, filtros)
      .then((data)=>{
        if(requestAtual) setFuncionarios(data)})

      .catch(()=> {
        if(requestAtual) setErros("Um erro ocorreu #31")})

      .finally(setCarregando(false));
    
    return (()=>{
      if(requestAtual) setCarregando (false);
    });    
  },[filtros]);

  const handleFiltro = (event) => {
    const{name,value} = event.target;
    setFiltros((currentFiltros)=> (
      {...currentFiltros,[name]:value}
    ));
  };

  //console.log(filtros)

  return (  
    <>
      <h1>Lista de Funcionários</h1>
      <button>teste</button>
      <DataTable 
      dados = {funcionarios} 
      carregando={carregando}
      erros = {erros}
      filtros = {filtros}
      handleFiltro={handleFiltro}
      />
      
    </> 
  );
}

export default App
