import time

import streamlit as st
from streamlit_confetti import confetti
import pandas
from services.services import cadastrar_produto, editar_produto_por_id, encontrar_produto_por_id, excluir_produto_por_id, listar_lucro_por_dia, listar_produtos, listar_produtos_por_lucro, registrar_venda

def run_app():
    st.title("Mercadados 🛒")
    st.write("Bem-vindo ao mercadados — seu gestor de estoque!")

    st.set_page_config(page_title="Mercadados", page_icon="🛒", layout="centered")

    tab_estoque_atual, tab_mais_vendidos, tab_mais_lucrativos, tab_gerenciar = st.tabs([
                                                                         "Estoque atual 📦", 
                                                                         "Mais vendidos 📈", 
                                                                         "Mais lucrativos 💰",
                                                                         "Gerenciar ⚙️"])

    with tab_estoque_atual:
      produtos_em_estoque = listar_produtos()
      df = pandas.DataFrame(produtos_em_estoque, columns=["ID", "Nome", "Preço", "Custo", "Estoque"])
      df['Preço'] = df['Preço'].apply(lambda x: f"R$ {x/100:.2f}")
      df['Custo'] = df['Custo'].apply(lambda x: f"R$ {x/100:.2f}")

  
      st.header("Produtos em estoque 📦")
      st.dataframe(df)

    with tab_mais_vendidos:
      st.header("Produtos mais vendidos 📈")
      produtos_por_lucro = listar_produtos_por_lucro()
      df = pandas.DataFrame(produtos_por_lucro, columns=["Nome", "Quantidade vendida", "Lucro total das vendas"])
      st.bar_chart(df, x="Nome", y="Quantidade vendida")
    
    with tab_mais_lucrativos:
      st.header("Produtos mais lucrativos 💰")

    # --- Gráfico por produto (ajustado para numérico) ---
      produtos_por_lucro = listar_produtos_por_lucro()
      df_produtos = pandas.DataFrame(
            produtos_por_lucro,
            columns=["Nome", "Quantidade vendida", "Lucro total"],
        )
      df_produtos["Lucro total"] = (
            df_produtos["Lucro total"].apply(lambda x: f"R$ {x/100:.2f}")
        )

      st.subheader("Lucro total por produto")
      st.bar_chart(
            df_produtos,
            x="Nome",
            y="Lucro total",
            color="Nome",
        )

        # --- NOVO: gráfico de lucro diário ---
      st.subheader("Lucro diário")

      lucro_por_dia = listar_lucro_por_dia()
      if lucro_por_dia:
            df_dias = pandas.DataFrame(
                lucro_por_dia,
                columns=["Data da venda", "Lucro total do dia"],
            )

            # Converter texto para data (opcional, mas melhora o eixo X)
            df_dias["Data da venda"] = pandas.to_datetime(df_dias["Data da venda"])

            # Converter de centavos para reais (número)
            df_dias["Lucro total do dia"] = df_dias["Lucro total do dia"] / 100.0

            st.line_chart(
                df_dias,
                x="Data da venda",
                y="Lucro total do dia",
            )

            # Se quiser também mostrar a tabela formatada:
            df_dias_view = df_dias.copy()
            df_dias_view["Lucro total do dia"] = df_dias_view[
                "Lucro total do dia"
            ].map(lambda x: f"R$ {x:.2f}")
            st.dataframe(df_dias_view[["Data da venda", "Lucro total do dia"]])
      else:
            st.info("Ainda não há vendas registradas para calcular o lucro diário.")

    with tab_gerenciar:
      st.header("Gerenciar produtos ⚙️")
      st.write("cadastre, edite ou exclua produtos")
      opcoes = ["Cadastrar produto", "Editar produto", "Excluir produto", "Vender Produto"]
      escolha = st.selectbox("Selecione uma ação", opcoes)


      # campos de entrada para cada ação
      if escolha == "Cadastrar produto":
       with st.form("form_cadastrar_produto"):

        st.write("Formulário para cadastrar produto")
        nome = st.text_input("Nome do produto", placeholder="Ex: Milho Verde")
        custo = st.number_input("Custo do produto", min_value=0, placeholder="Ex: 2999 (R$ 29,99)")
        preco = st.number_input("Preço do produto", min_value=0, placeholder="Ex: 3999 (R$ 39,99)")
        estoque = st.number_input("Estoque do produto", min_value=0, placeholder="Ex: 100")
        if st.form_submit_button("Cadastrar"):

            cadastrar_produto(nome, custo, preco, estoque)
            emojis = [
                {"emoji": "🎉", "score": 0.5},
                {"emoji": "🎊", "score": 0.5},
            ]
            confetti(emojis) # type: ignore
            st.write(f"Produto '{nome}' cadastrado com sucesso! ✅")
            time.sleep(3)
            st.rerun()
        else:
            st.write("Preencha os campos para cadastrar um produto.")

      elif escolha == "Editar produto":
       df = pandas.DataFrame(produtos_em_estoque, columns=["ID", "Nome", "Preço", "Custo", "Estoque"])
       id = st.selectbox("Selecione o ID do produto para editar", df["ID"])

       produto_found = encontrar_produto_por_id(id)

       with st.form("form_editar_produto"):
        # implementar codigo pra atualizar a interface ao selecionar o produto, para mostrar os dados atuais
        nome = st.text_input("Nome do produto", value=produto_found[1], placeholder=produto_found[1])
        custo = st.number_input("Custo do produto", min_value=produto_found[2], placeholder="Ex: 2999 (R$ 29,99)")
        preco = st.number_input("Preço do produto", min_value=produto_found[3], placeholder="Ex: 3999 (R$ 39,99)")
        estoque = st.number_input("Estoque do produto", min_value=produto_found[4], placeholder="Ex: 100")

        if st.form_submit_button("Concluir edição"):
            st.write(f"Produto '{nome}' editado com sucesso! ✅")
            editar_produto_por_id(id, str(nome), int(custo), int(preco), int(estoque))
        else:
          st.write("Preencha os campos para editar o produto.")
      
      elif escolha == "Excluir produto":
         df = pandas.DataFrame(produtos_em_estoque, columns=["ID", "Nome", "Preço", "Custo", "Estoque"])
         id_excluir = st.selectbox("Selecione o ID do produto para excluir", df["ID"])

         product_found = encontrar_produto_por_id(id_excluir)
         st.write(f"Tem certeza que deseja excluir o produto '{product_found[1]}?' 🗑️")

         with st.form("form_excluir_produto"):
          if st.form_submit_button("Confirmar exclusão"):
              st.write(f"Produto '{product_found[1]}' excluído com sucesso! ✅")
              excluir_produto_por_id(id_excluir)
          else:
              st.write("Selecione um produto para excluir.")

      elif escolha == "Vender Produto":
          df = pandas.DataFrame(produtos_em_estoque, columns=["ID", "Nome", "Preço", "Custo", "Estoque"])
          id_vender = st.selectbox("Selecione o ID do produto para vender", df["ID"])
  
          product_found = encontrar_produto_por_id(id_vender)
          st.write(f"Quantas unidades do produto '{product_found[1]}' deseja vender? 🛒")
  
          with st.form("form_vender_produto"):
            quantidade = st.number_input("Quantidade a vender", min_value=1, max_value=product_found[4], placeholder="Ex: 5")
            valor_unitario = st.number_input("Valor da venda", min_value=product_found[2], placeholder="Ex: 3999 (R$ 39,99)")
  
            if st.form_submit_button("Registrar venda"):
                st.write(f"Venda de {quantidade} unidades do produto '{product_found[1]}' registrada com sucesso! ✅")
                registrar_venda(id_vender, int(quantidade), int(valor_unitario))
            else:
                st.write("Preencha os campos para registrar a venda.")

run_app()
