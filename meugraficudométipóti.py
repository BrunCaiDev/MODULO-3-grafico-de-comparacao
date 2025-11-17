import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# Gráfico de dados de Comparação profissional


# Dados:

dados = {
    "Habilidades": ["Inglês", "Programação", "Responsabilidade", "Proatividade", "Experiência"],
    "Nível de Conhecimento de 0 a 10": [8.5, 6.0, 9.0, 7.5, 6.7],
}

df = pd.DataFrame(dados)


sns.barplot(data=df, x='Habilidades', y='Nível de Conhecimento de 0 a 10', palette='viridis', color='blue')
plt.title("Dados de Comparação profissional")




plt.show()








