#instalar o sqlalchemy
# pip install sqlalchemyN
# importar a biblioteca responsavel por criar a conexão com banco

from sqlalchemy import create_engine


# IMporta os tipos de dados das colunas do banco
from sqlalchemy import Column, Integer, String, Float, Boolean



# Iporta a classe base usada para criar os modelos orm
from sqlalchemy.orm import declarative_base

# Imports a ferramneta para criar sessoões no banco
from sqlalchemy.orm import sessionmaker





#criar a classe base do orm
Base = declarative_base()


# Classe = tabela no banco
# Atributo = Coluna
# Objeto = Linha da tabela





# Classe Produto representando a yabela do banco
class Produto(Base):
    #nome da tabela
    __tablename__ = "produtos"



    #criar coluna
    id = Column(Integer, primary_key=True)



    # coluna do nome
    nome = Column(String(100))


    #coluna de preço
    preco = Column(Float)

    #coluna de estoque
    estoque = Column(Integer)

    #coluna ativo
    ativo = Column(Boolean)

    #Metodo construtor
    def __init__(self, nome, preco, estoque, ativo ):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.ativo = ativo


    #função para exibir os valores
    def __repr__(self):
        return f"Produto (id={self.id} - nome={self.nome} - preço={self.preco} - estoque={self.estoque} - ativo={self.ativo})"
    

#criar a conexão
# log do banco de dados para ativar = echo=True
engine = create_engine("sqlite:///estoque.db", echo=False)



#Criar as tabelas - se ainda naõ existirem
Base.metadata.create_all(engine)



#Criar uma fabrica de sessões
Session = sessionmaker(bind=engine)


#Criar um carrinho de (sessão ativa no banco)
session = Session()

#Criar - cadastrar
#Como criar um objeto 
#produto1 = Produto("Notebook", 2000, 50, True)
#produto2 = Produto("monitor", 600, 70, True)
#produto3 = Produto("mouse", 120, 100, True)
#produto4 = Produto("teclado", 300, 50, True)
#produto5 = Produto("jbl", 1500, 50, True)
#produto6 = Produto("celular", 1500, 50, True)

#session.add(produto1)
#session.add(produto2)
#session.add(produto3)
#session.add(produto4)
#session.add(produto5)
# session.add(produto6)


# #salvar no banco
# session.commit()




#Buscar todos os produtos - listar
# produtos = session.query(Produto).all()


# for produto in produtos:
#     print(produto)

#Buscar um único produtos

# buscar_produto = session.query(Produto).filter(Produto.id == 3).first()
# print(buscar_produto)

# buscar_produto = session.query(Produto).filter(Produto.id < 4).all()
# print(buscar_produto)

# for produto in buscar_produto:
#     print(produto)

#buscar estoque baixo
# buscar_estoque_baixo = session.query(Produto).filter(Produto.estoque < 70).all()

# for produto in buscar_estoque_baixo:
#     print(produto)

# Buscar parcial - reconsiderando letras maiúsculas e minúsculas
# 

# buscar id ou nomes
buscar_produto2 = session.query(Produto).filter_by(id=4).first()
print(buscar_produto2)

#Top produtos com estoque baixo - limitando a busca
# top_produtos = session.query(Produto).order_by(Produto.estoque).all()
# top_produtos = session.query(Produto).order_by(Produto.estoque.desc()).all()
# for p in top_produtos:
#     print(p)

# Limitando a quantidade de registro
# top3_produtos = session.query(Produto).order_by(Produto.estoque).limit(3).all()
# for p in top3_produtos:
#     print(p)

#Contar registros
# qtd = session.query(Produto).count()
# print(qtd)

# UPDATE - Atualizar
buscar_produto_update = session.query(Produto).filter(Produto.id == 3).first()

#Atualizar um registro
buscar_produto_update.nome =  "pc gamer"

session.commit()

#Delte 
produto_delete = session.query(Produto).filter(Produto.id == 3).first()

session.delete(produto_delete)

session.commit()