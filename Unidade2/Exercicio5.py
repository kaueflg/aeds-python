import matplotlib.pyplot as plt

class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade

    def __str__(self):
        return f"'{self.titulo}' por {self.autor}, Gênero: {self.genero}, Quantidade: {self.quantidade}"

biblioteca = []

def adicionar_livro(titulo, autor, genero, quantidade):
    # Verifica se o livro já existe na biblioteca pelo título para atualizar a quantidade
    for livro in biblioteca:
        if livro.titulo.lower() == titulo.lower():
            livro.quantidade += quantidade
            print(f"A quantidade do livro '{titulo}' foi atualizada para {livro.quantidade}.")
            return
    # Se não existir, cria novo livro
    novo_livro = Livro(titulo, autor, genero, quantidade)
    biblioteca.append(novo_livro)
    print(f"'{titulo}' foi adicionado à biblioteca com quantidade {quantidade}.")

def listar_livros():
    if not biblioteca:
        print("A biblioteca está vazia.")
    else:
        print("\nLista de livros na biblioteca:")
        for livro in biblioteca:
            print(livro)

def buscar_livro(titulo):
    print(f"\nBuscando livro com título '{titulo}':")
    encontrados = [livro for livro in biblioteca if titulo.lower() in livro.titulo.lower()]
    if encontrados:
        for livro in encontrados:
            print(livro)
    else:
        print("Nenhum livro encontrado com esse título.")

def gerar_grafico():
    # Cria dicionário para somar quantidades por gênero
    genero_quantidade = {}
    for livro in biblioteca:
        genero_quantidade[livro.genero] = genero_quantidade.get(livro.genero, 0) + livro.quantidade

    generos = list(genero_quantidade.keys())
    quantidades = list(genero_quantidade.values())

    plt.bar(generos, quantidades)
    plt.xlabel('Gêneros')
    plt.ylabel('Quantidade de Livros')
    plt.title('Quantidade de Livros por Gênero na Biblioteca')

    # Adiciona valores acima das barras
    for i, val in enumerate(quantidades):
        plt.text(i, val + 0.1, str(val), ha='center')

    plt.tight_layout()
    plt.show()


# Exemplos de uso:
adicionar_livro("O Senhor dos Anéis: A Sociedade do Anel", "J.R.R. Tolkien", "Fantasia", 3)
adicionar_livro("O Código Da Vinci", "Dan Brown", "Suspense", 2)
adicionar_livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", "Filosofia", 5)
adicionar_livro("Orgulho e Preconceito", "Jane Austen", "Romance", 4)
adicionar_livro("Harry Potter e a Pedra Filosofal", "J.K. Rowling", "Fantasia", 7)

listar_livros()

buscar_livro("Código")
buscar_livro("Harry")

gerar_grafico()
