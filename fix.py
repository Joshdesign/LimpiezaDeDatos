import json

with open("limpieza_datos.ipynb", "r") as f:
    nb = json.load(f)

for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        source = cell.get("source", [])
        for i, line in enumerate(source):
            line = line.replace("marplotlib.pyplot", "matplotlib.pyplot")
            line = line.replace("stye=\"Whitegrid\"", "style=\"whitegrid\"")
            line = line.replace("rcParmams", "rcParams")
            line = line.replace("font.sans.serif", "font.sans-serif")
            source[i] = line

with open("limpieza_datos.ipynb", "w") as f:
    json.dump(nb, f, indent=1)
