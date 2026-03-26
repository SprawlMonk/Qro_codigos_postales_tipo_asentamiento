import pandas as pd

def get_delegacion(cp):
    if cp == 76000:
        return "Centro Histórico"
    elif 76070 <= cp <= 76080:
        return "Villa Cayetano Rubio"
    elif cp in [76115, 76116]:
        return "Félix Osores Sotomayor"
    elif cp in [76220, 76225]:
        return "Santa Rosa Jáuregui"
    elif 76120 <= cp <= 76127:
        return "Epigmenio González"
    elif 76130 <= cp <= 76139:
        return "Felipe Carrillo Puerto"
    elif 76000 <= cp <= 76060:
        return "Josefa Vergara y Hernández"
    else:
        return "Otro"

# Sample test cases
test_cps = [76000, 76010, 76075, 76115, 76122, 76135, 76220, 77000]
for cp in test_cps:
    print(f"CP {cp}: {get_delegacion(cp)}")

df = pd.read_csv('data/codigos_postales.csv')
df['Delegación'] = df['Código Postal'].apply(get_delegacion)
print("\nFirst rows with new column:")
print(df[['Código Postal', 'Delegación']].head(20))
