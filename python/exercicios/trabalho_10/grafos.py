from collections import deque
class Ponto:
    def __init__(self, vertice, vizinhos=None):
        self.vertice = vertice
        self.vizinhos = vizinhos if vizinhos is not None else []


class Grafo:
    # Definido o dicionario com nome: objeto
    def __init__(self):
        self.pontos = {}
    #Metodo de inserção de ponto
    def inserir_ponto(self, nome):
        if nome not in self.pontos:
            self.pontos[nome] = Ponto(nome)
            return True
        return False
    #Metodo de deletar ponto
    def deletar_ponto(self, nome):
        if nome in self.pontos:
            ponto_remover = self.pontos[nome]
            # 1. Remove o ponto das listas de vizinhos de todos os outros pontos
            for outro_ponto in self.pontos.values():
                if ponto_remover in outro_ponto.vizinhos:
                    outro_ponto.vizinhos.remove(ponto_remover)
            # 2. Remove o ponto do dicionário principal
            del self.pontos[nome]
            print(f'Ponto{ponto_remover.vertice} foi deletado.')
            return True
        return False

    def inserir_vizinhanca(self, origem, destino):
        if origem == destino:
            return False  # Evita laço nele mesmo (opcional)
        if origem in self.pontos and destino in self.pontos:
            ponto_origem = self.pontos[origem]
            ponto_destino = self.pontos[destino]

            if ponto_destino not in ponto_origem.vizinhos:
                ponto_origem.vizinhos.append(ponto_destino)
            if ponto_origem not in ponto_destino.vizinhos:
                ponto_destino.vizinhos.append(ponto_origem)
            return True
        return False

        # --- BUSCA EM LARGURA (BFS - USA DEQUE COMO FILA / FIFO) ---
    def bfs(self, inicio):
        if inicio not in self.pontos:
            raise ValueError(f"Vértice inicial '{inicio}' não encontrado no grafo.")

        ponto_inicial = self.pontos[inicio]
        fila = deque([ponto_inicial])      # Inicia a fila com o objeto Ponto inicial
        visitados = {ponto_inicial}        # Conjunto para não visitar o mesmo ponto duas vezes
        ordem_visitacao = []               # Lista para guardar a sequência final

        while fila:
            # FIFO: Tira o PRIMEIRO que entrou (igual ao atender_cliente da ficha normal)
            atual = fila.popleft()
            ordem_visitacao.append(atual.vertice)

            for vizinho in atual.vizinhos:
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    fila.append(vizinho)   # Entra no FINAL da fila

        return ordem_visitacao

    # --- BUSCA EM PROFUNDIDADE (DFS - USA DEQUE COMO PILHA / LIFO) ---
    def dfs(self, inicio):
        if inicio not in self.pontos:
            raise ValueError(f"Vértice inicial '{inicio}' não encontrado no grafo.")

        ponto_inicial = self.pontos[inicio]
        pilha = deque([ponto_inicial])     # Inicia a pilha com o objeto Ponto inicial
        visitados = set()                  # Controla quem já foi processado
        ordem_visitacao = []               # Lista para guardar a sequência final

        while pilha:
            # LIFO: Tira o ÚLTIMO que entrou (topo da pilha)
            atual = pilha.pop()

            if atual not in visitados:
                visitados.add(atual)
                ordem_visitacao.append(atual.vertice)

                # Inverte os vizinhos ao empilhar para visitar na ordem natural (ex: B antes de C)
                for vizinho in reversed(atual.vizinhos):
                    if vizinho not in visitados:
                        pilha.append(vizinho)  # Entra no TOPO (final) da pilha

        return ordem_visitacao

    # --- FORMAS DE IMPRESSÃO ---
    def imprimir_lista(self):
        print("\n--- 1. LISTA DE ADJACÊNCIA ---")
        for nome, obj in self.pontos.items():
            vizinhos_nomes = [v.vertice for v in obj.vizinhos]
            print(f"[{nome}] -> {vizinhos_nomes}")

    def imprimir_matriz(self):
        print("\n--- 2. MATRIZ DE ADJACÊNCIA ---")
        nomes = list(self.pontos.keys())
        if not nomes:
            print("Grafo vazio.")
            return

        # Cabeçalho das colunas
        print("    " + "  ".join(nomes))
        print("   " + "---" * len(nomes))

        # Linhas da matriz
        for nome_linha in nomes:
            obj_linha = self.pontos[nome_linha]
            linha_valores = []
            for nome_coluna in nomes:
                obj_coluna = self.pontos[nome_coluna]
                # Se obj_coluna está nos vizinhos de obj_linha, coloca 1, senão 0
                valor = "1" if obj_coluna in obj_linha.vizinhos else "0"
                linha_valores.append(valor)
            print(f"{nome_linha} | " + "  ".join(linha_valores))

    def imprimir_grafo(self):
        print("\n--- 3. ESTRUTURA VISUAL DO GRAFO ---")
        if not self.pontos:
            print("Grafo vazio.")
            return
        arestas_exibidas = set()
        print(f"Total de Vértices: {len(self.pontos)}")
        for nome, obj in self.pontos.items():
            grau = len(obj.vizinhos)
            conexoes = ", ".join([v.vertice for v in obj.vizinhos]) or "Isolado"
            print(f"  ● Vértice ({nome}) [Grau {grau}] conectado a: {conexoes}")
            for viz in obj.vizinhos:
                par = tuple(sorted([nome, viz.vertice]))
                arestas_exibidas.add(par)
        print(f"Arestas únicas ({len(arestas_exibidas)}): {sorted(list(arestas_exibidas))}")


# --- INTERAÇÃO DO USUÁRIO (INPUT) ---
def executar_sistema():
    meu_grafo = Grafo()
    # Inserindo os vertices iniciais
    for letra in ['A', 'B', 'C', 'D', 'E', 'F']:
        meu_grafo.inserir_ponto(letra)

    while True:
        print("\n" + "=" * 50)
        print("--- MENU DE OPÇÕES ---")
        print("1. Cadastrar Pontos")
        print("2. Cadastrar Vizinhos")
        print("3. Deletar Ponto")
        print("4. Imprimir (Lista, Matriz e Grafo)")
        print("5. Busca BFS (Fila em Largura)")
        print("6. Busca DFS (Pilha em Profundidade)")
        print("0. Sair do Sistema")
        print("=" * 50)

        opcao = input("Escolha a operação que deseja realizar: ").strip()

        try:
            if opcao == "1":
                entrada_vertices = input("Informe os nomes dos vértices separados por vírgula (ex: G, H): ")
                for nome in entrada_vertices.split(','):
                    nome_formatado = nome.strip().upper()
                    if nome_formatado:
                        if meu_grafo.inserir_ponto(nome_formatado):
                            print(f"[Sucesso] -> Vértice '{nome_formatado}' inserido.")
                        else:
                            print(f"[Aviso] -> Vértice '{nome_formatado}' já existe.")

            elif opcao == "2":
                for nome_vertice in meu_grafo.pontos:
                    entrada_vizinhos = input(
                        f"Informe os vizinhos de '{nome_vertice}' (separados por vírgula ou Enter para pular): "
                    )
                    # CORRIGIDO: Agora o 'if' está DENTRO do loop 'for nome_vertice'
                    if entrada_vizinhos.strip():
                        for vizinho in entrada_vizinhos.split(','):
                            vizinho_limpo = vizinho.strip().upper()
                            if vizinho_limpo:
                                if meu_grafo.inserir_vizinhanca(nome_vertice, vizinho_limpo):
                                    print(f"  [OK] '{nome_vertice}' <-> '{vizinho_limpo}'")
                                else:
                                    print(f"  [Erro] Não foi possível ligar '{nome_vertice}' e '{vizinho_limpo}'.")

            elif opcao == "3":
                alvo = input("Informe o nome do vértice que deseja deletar: ").strip().upper()
                if meu_grafo.deletar_ponto(alvo):
                    print(f"[Sucesso] -> Vértice '{alvo}' e suas ligações foram removidos.")
                else:
                    print(f"[Erro] -> Vértice '{alvo}' não encontrado.")

            elif opcao == "4":
                meu_grafo.imprimir_lista()
                meu_grafo.imprimir_matriz()
                meu_grafo.imprimir_grafo()

            elif opcao == "5":
                inicio = input("Informe o vértice inicial para o BFS: ").strip().upper()
                resultado = meu_grafo.bfs(inicio)
                print(f"\n[BFS - Largura a partir de {inicio}]: {' -> '.join(resultado)}")

            elif opcao == "6":
                inicio = input("Informe o vértice inicial para o DFS: ").strip().upper()
                resultado = meu_grafo.dfs(inicio)
                print(f"\n[DFS - Profundidade a partir de {inicio}]: {' -> '.join(resultado)}")

            elif opcao == "0":
                print("Encerrando o sistema.")
                break

            else:
                print("[ERRO] -> Opção inválida! Escolha um número de 0 a 6.")

        except (IndexError, ValueError) as e:
            print(f"[FALHA NA OPERAÇÃO]: {e}")


if __name__ == '__main__':
    executar_sistema()