"""
Baixa os dados públicos da Olist (e-commerce brasileiro) para a pasta dados/.

Fonte original: Kaggle - "Brazilian E-Commerce Public Dataset by Olist"
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  (licença CC BY-NC-SA 4.0)

Aqui baixamos de uma cópia pública no GitHub, para não precisar de conta no Kaggle.
"""
from pathlib import Path
import urllib.request

BASE = "https://raw.githubusercontent.com/Athospd/work-at-olist-data/master/datasets/"
ARQUIVOS = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
]

pasta = Path(__file__).parent / "dados"
pasta.mkdir(exist_ok=True)
for nome in ARQUIVOS:
    destino = pasta / nome
    if destino.exists():
        print(f"já existe: {nome}")
        continue
    print(f"baixando {nome}...")
    urllib.request.urlretrieve(BASE + nome, destino)
print("Pronto! Agora abra o analise_ecommerce.ipynb.")
