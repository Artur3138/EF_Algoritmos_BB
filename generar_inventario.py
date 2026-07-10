
import json, random
from datetime import datetime,timedelta

catalogo=[]
cats={'Alimentos': ['Arroz', 'Azúcar', 'Fideos', 'Aceite', 'Harina', 'Sal', 'Chocolate', 'Galletas', 'Atún', 'Mayonesa', 'Ketchup', 'Mermelada', 'Avena', 'Lentejas', 'Frijoles', 'Cereal', 'Miel', 'Pan Molde', 'Sopa Instantánea', 'Ajos'], 'Bebidas': ['Leche', 'Yogur', 'Coca-Cola', 'Pepsi', 'Inca Kola', 'Agua Cielo', 'Agua San Luis', 'Jugo de Naranja', 'Jugo de Manzana', 'Café', 'Té', 'Energizante', 'Bebida Isotónica', 'Chocolate Bebible', 'Néctar'], 'Limpieza': ['Detergente Ariel', 'Detergente Bolívar', 'Cloro Sapolio', 'Lejía', 'Lavavajillas', 'Desinfectante', 'Suavizante', 'Limpiavidrios', 'Escoba', 'Recogedor', 'Esponja', 'Limpiador Multiuso', 'Bolsa Basura', 'Ambientador', 'Cera Piso'], 'Higiene Personal': ['Jabón Dove', 'Jabón Bolívar', 'Jabón Protex', 'Shampoo Pantene', 'Shampoo Head & Shoulders', 'Acondicionador Sedal', 'Pasta Dental Colgate', 'Pasta Dental Oral-B', 'Cepillo Dental', 'Papel Higiénico Elite', 'Papel Higiénico Suave', 'Toallas Húmedas', 'Desodorante Rexona', 'Desodorante Nivea', 'Crema Corporal']}
for cat,items in cats.items():
    for item in items:
        catalogo.append((f"{item} ",cat))

inventario={}
for i in range(1,10001):
    nombre,categoria=random.choice(catalogo)
    codigo=f"P{i:05d}"
    inventario[codigo]={
        "nombre":nombre,
        "categoria":categoria,
        "stock":random.randint(0,500),
        "precio":round(random.uniform(1.5,120),2),
        "fecha_vencimiento":(datetime.today()+timedelta(days=random.randint(30,730))).strftime("%Y-%m-%d"),
        "almacen":random.randint(1,3),
        "volumen":0.005
    }

with open("inventario.json","w",encoding="utf-8") as f:
    json.dump(inventario,f,indent=4,ensure_ascii=False)

print("Catálogo:",len(catalogo),"productos base")
print("Inventario generado con",len(inventario),"productos")
