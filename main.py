import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/Emery/Downloads/CAvideos.csv (1).zip", compression='zip')
df.columns = df.columns.str.strip()
df = df.drop_duplicates()
df['trending_date'] = pd.to_datetime(df['trending_date'], errors='coerce')

# Chaînes les plus populaires
top_channel = df['channel_title'].value_counts().head(10)
ax1 = top_channel.plot(kind='barh', figsize=(10, 6), color='mediumorchid')
plt.title("Top 10 des chaînes les plus tendances")
plt.xlabel("Nombre de vidéos")
plt.ylabel("Chaînes")
for i, v in enumerate(top_channel):
    ax1.text(v + 1, i, str(v), va='center')
plt.tight_layout()
plt.show()

# Titres les plus fréquents
df['title'] = df['title'].str.lower().str.strip()
top_titles = df['title'].value_counts().head(10)
ax2 = top_titles.plot(kind='bar', figsize=(10, 6), color='darkcyan')
plt.title("Titres les plus fréquents dans les tendances")
plt.xlabel("Titres")
plt.ylabel("Occurrences")
plt.xticks(rotation=45, ha='right')
for i, v in enumerate(top_titles):
    ax2.text(i, v + 1, str(v), ha='center')
plt.tight_layout()
plt.show()

# Nombre de vidéos par année
df['annee'] = df['trending_date'].dt.year
videos_par_annee = df['annee'].value_counts().sort_index()
ax3 = videos_par_annee.plot(kind='bar', figsize=(10, 6), color='steelblue')
plt.title("Nombre de vidéos tendances par année")
plt.xlabel("Année")
plt.ylabel("Nombre de vidéos")
plt.xticks(rotation=0)
for i, v in enumerate(videos_par_annee):
    ax3.text(i, v + 1, str(v), ha='center')
plt.tight_layout()
plt.show()






