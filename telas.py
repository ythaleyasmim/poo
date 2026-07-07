import tkinter as tk
from tkinter import messagebox
import winsound

from cliente import Cliente
from pedido import Pedido



COR_FUNDO = "#ffd1dc"
COR_CAIXA = "#ffe6ee"
COR_BOTAO = "#ff69b4"
COR_TEXTO = "#8b005d"



class Cadastro:


    def __init__(self, root):

        self.root = root

        self.root.title("Iasmina's Lanchonete")
        self.root.geometry("500x500")
        self.root.configure(bg=COR_FUNDO)


        titulo = tk.Label(
            root,
            text="🍔 Iasmina's Lanchonete 🍔",
            font=("Arial",22,"bold"),
            bg=COR_FUNDO,
            fg=COR_TEXTO
        )

        titulo.pack(pady=20)


        tk.Label(
            root,
            text="Cadastro do Cliente",
            font=("Arial",16,"bold"),
            bg=COR_FUNDO
        ).pack()



        self.nome = self.criar_campo(
            "Nome:"
        )


        self.telefone = self.criar_campo(
            "Telefone:"
        )


        self.endereco = self.criar_campo(
            "Endereço:"
        )



        botao = tk.Button(
            root,
            text="Continuar",
            bg=COR_BOTAO,
            fg="white",
            font=("Arial",12,"bold"),
            width=15,
            command=self.abrir_pedido
        )

        botao.pack(pady=30)



        root.bind(
            "<Return>",
            lambda evento:self.abrir_pedido()
        )



    def criar_campo(self,texto):

        tk.Label(
            self.root,
            text=texto,
            bg=COR_FUNDO
        ).pack()


        entrada=tk.Entry(
            self.root,
            width=35,
            font=("Arial",12)
        )


        entrada.pack(pady=5)


        return entrada



    def abrir_pedido(self):

        if self.nome.get()=="":
            messagebox.showwarning(
                "Aviso",
                "Digite seu nome."
            )
            return



        cliente=Cliente(
            self.nome.get(),
            self.telefone.get(),
            self.endereco.get()
        )


        nova=tk.Toplevel(self.root)

        PedidoTela(
            nova,
            cliente
        )





class PedidoTela:


    def __init__(self,janelacliente,cliente):


        self.cliente=cliente
        self.pedido=Pedido()

        self.janela=janelacliente


        self.janela.title(
            "Cardápio"
        )

        self.janela.geometry(
            "600x600"
        )

        self.janela.configure(
            bg=COR_FUNDO
        )


        tk.Label(
            self.janela,
            text="Nosso Cardápio",
            font=("Arial",22,"bold"),
            bg=COR_FUNDO,
            fg=COR_TEXTO
        ).pack(pady=20)


        tk.Label(
            self.janela,
            text="Digite a quantidade desejada:",
            bg=COR_FUNDO
        ).pack()



        self.menu={

            "Hambúrguer":15,
            "Batata Frita":10,
            "Refrigerante":6,
            "Milk Shake":12,
            "Pizza":25

        }



        self.quantidades={}



        for produto,preco in self.menu.items():

            quadro=tk.Frame(
                self.janela,
                bg=COR_CAIXA
            )

            quadro.pack(
                fill="x",
                padx=50,
                pady=5
            )


            tk.Label(
                quadro,
                text=f"{produto} - R${preco}",
                width=25,
                bg=COR_CAIXA,
                fg=COR_TEXTO,
                font=("Arial",11,"bold")
            ).pack(
                side="left"
            )


            entrada=tk.Entry(
                quadro,
                width=10,
                justify="center"
            )


            entrada.insert(
                0,
                "0"
            )


            entrada.pack(
                side="right",
                padx=10
            )


            self.quantidades[produto]=entrada




        tk.Button(
            self.janela,
            text="Finalizar Pedido",
            bg=COR_BOTAO,
            fg="white",
            font=("Arial",12,"bold"),
            command=self.finalizar
        ).pack(pady=30)



        self.janela.bind(
            "<Return>",
            lambda evento:self.finalizar()
        )





    def finalizar(self):


        try:


            for produto,preco in self.menu.items():


                quantidade=int(
                    self.quantidades[produto].get()
                )


                if quantidade>0:

                    self.pedido.adicionar_produto(
                        produto,
                        quantidade,
                        preco
                    )



        except ValueError:


            messagebox.showerror(
                "Erro",
                "Digite apenas números."
            )

            return



        if len(self.pedido.produtos)==0:

            messagebox.showwarning(
                "Aviso",
                "Escolha algum produto."
            )

            return



        nova=tk.Toplevel(
            self.janela
        )


        Confirmacao(
            nova,
            self.cliente,
            self.pedido
        )





class Confirmacao:


    def __init__(self,janela,cliente,pedido):


        self.janela=janela


        self.janela.title(
            "Confirmação"
        )


        self.janela.geometry(
            "500x500"
        )


        self.janela.configure(
            bg=COR_FUNDO
        )



        tk.Label(
            janela,
            text="✅ Pedido Confirmado",
            font=("Arial",22,"bold"),
            bg=COR_FUNDO,
            fg=COR_TEXTO
        ).pack(
            pady=20
        )



        texto=f"""
Cliente:
{cliente.nome}

Telefone:
{cliente.telefone}

Endereço:
{cliente.endereco}


----------------------

Produtos:
"""



        for item in pedido.produtos:

            texto+=(
                f"\n{item['nome']} "
                f"x{item['quantidade']}"
            )


        texto+=(
            f"\n\nTotal: R$ {pedido.calcular_total():.2f}"
        )



        tk.Label(
            janela,
            text=texto,
            bg=COR_FUNDO,
            justify="left",
            font=("Arial",12)
        ).pack()



        tk.Button(
            janela,
            text="Concluir",
            bg=COR_BOTAO,
            fg="white",
            font=("Arial",12,"bold"),
            command=self.final
        ).pack(
            pady=20
        )



    def final(self):

        winsound.Beep(1000, 500)


        messagebox.showinfo(
            "Sucesso",
            "Compra realizada com sucesso!"
        )

        self.janela.destroy()