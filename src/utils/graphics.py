import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

class Graphics:

    def __init__(self, df):
        self.df = df

    def mostrar_graficas(self, columna: str):
        """ Funcion para mostrar Histograma, Boxplot y Scatterplot para una única columna del DataFrame."""
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))

        # Error 1 corregido: kde solo para variables numéricas
        es_numerica = pd.api.types.is_numeric_dtype(self.df[columna])

        #Histogramas
        sns.histplot(data=self.df, x=columna, ax=axes[0], kde=es_numerica,
                     bins=30, color='royalblue', edgecolor='white', linewidth=0.5, alpha=0.7)
        axes[0].set_title(f'Histograma de {columna}')

        # Boxplots
        sns.boxplot(
            data=self.df,
            x=columna,
            ax=axes[1],
            color='royalblue',
            width=0.5,
            linewidth=1,
            fliersize=4,
            flierprops={
                'marker': 'o',
                'markerfacecolor': 'red',
                'markeredgecolor': 'none',
                'alpha': 0.4
            },
            boxprops={'edgecolor': 'black', 'alpha': 0.8},
        )
        axes[1].set_title(f'Boxplot de {columna}')

        # Scatterplots
        sns.scatterplot(x=self.df.index, y=self.df[columna], ax=axes[2], color='red')
        axes[2].set_title(f'ScatterPlot de {columna}')
        axes[2].set_xlabel(columna)

        plt.tight_layout()
        plt.show()