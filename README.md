# 🛒 Análise de E-commerce Brasileiro: o que derruba a nota do cliente?

Análise exploratória de **~100 mil pedidos reais** de um marketplace brasileiro (Olist, 2016–2018) com **Python, Pandas e Matplotlib**, para responder:

> **O que mais influencia a satisfação dos clientes e onde estão as oportunidades de vendas?**

📓 **[Ver o notebook completo](analise_ecommerce.ipynb)**

---

## 🔑 Principal descoberta: atraso na entrega derruba a avaliação

![Nota média pelo tempo de entrega](imagens/nota_por_tempo_entrega.png)

- Pedidos entregues em **até 7 dias** têm nota média de **4,40**; acima de **30 dias**, a nota cai para **2,16**.
- Quando o pedido chega **depois da data prometida**, a nota média cai de **4,28 para 2,55**.
- **8,1%** dos pedidos entregues atrasaram.

## 📈 Vendas ao longo do tempo

![Pedidos por mês](imagens/pedidos_por_mes.png)

- O volume de pedidos cresceu ao longo de 2017 e se estabilizou em 2018.
- A **Black Friday de novembro/2017** foi o maior pico: **+63%** de pedidos em relação a outubro.
- Receita em produtos: **R$ 13,6 milhões**, com ticket médio de **R$ 137,75** por pedido.

## 🗺️ Clientes e tempo de entrega por estado

![Estados](imagens/estados.png)

- **São Paulo** concentra **42%** dos pedidos e recebe em **7 dias** (mediana).
- Estados do Norte e Nordeste, como **AM, RR, AP e AL**, levam de **22 a 25 dias**.

## 🏷️ Categorias e pagamentos

![Categorias e pagamentos](imagens/categorias_pagamentos.png)

- As categorias que mais faturam são **Beleza e saúde**, **Relógios e presentes** e **Cama, mesa e banho**.
- **Cartão de crédito** é usado em cerca de **74%** dos pagamentos, com média de **3,5 parcelas**.

---

## 💡 Recomendações para o negócio

| O que os dados mostram | Recomendação |
|---|---|
| Entregas longas e atrasadas derrubam a nota | Tratar prazo como prioridade de satisfação; prometer prazos realistas e avisar antes de atrasar |
| Norte e Nordeste esperam 3x mais que SP | Parcerias logísticas ou centros de distribuição regionais |
| Black Friday é o maior pico do ano | Planejar estoque e transporte com antecedência |
| Cartão parcelado domina | Destacar o parcelamento nas campanhas |

## 🧰 Tecnologias

`Python` · `Pandas` (junção de tabelas, agrupamentos, datas) · `Matplotlib` (visualização) · `Jupyter Notebook`

## ▶️ Como rodar

```bash
pip install -r requirements.txt
python baixar_dados.py          # baixa os CSVs públicos para a pasta dados/
jupyter notebook analise_ecommerce.ipynb
```

## 📁 Estrutura

```
├── analise_ecommerce.ipynb   # análise completa, passo a passo e comentada
├── baixar_dados.py           # baixa os dados públicos
├── imagens/                  # gráficos usados neste README
└── requirements.txt
```

## 🚀 Próximos passos

- Testar estatisticamente se a diferença de nota entre pedidos no prazo e atrasados é significativa (ex.: teste de Mann-Whitney).
- Criar um modelo simples (regressão logística) para prever se um pedido vai receber nota baixa (1 ou 2) a partir do prazo de entrega, do frete e do estado.
- Medir quanto o frete pesa no valor do pedido em cada região e se isso também afeta a satisfação.
- Levar as principais métricas para um dashboard interativo (veja o [dashboard-ecommerce-streamlit](https://github.com/kennedyGama7/dashboard-ecommerce-streamlit)).

## 📚 Dados

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle, licença CC BY-NC-SA 4.0). Dados reais e anonimizados.

---

Feito por **[João Kennedy Gama](https://www.linkedin.com/in/kennedygama/)** · estudante de Tecnologia em Informática para Negócios (FATEC Mauá)
