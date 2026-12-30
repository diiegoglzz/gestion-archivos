import argparse 
import json
import os

DATA_FILE = "tareas.json"

def cargar():
	if not os.path.exists(DATA_FILE):
		return []
	with open(DATA_FILE, 'r', encoding="utf-8") as f:
		return json.load(f)

def guardar(tareas):
	with open(DATA_FILE, 'w', encoding="utf-8") as f:
		json.dump(tareas, f, ensure_ascii=False, indent=2)

def cmd_list():
	tareas = cargar()
	if not tareas:
		print("No  hay tareas")
		return
	for i, t in enumerate(tareas, 1):
		print(f"{i}. {t['nombre']}")

def cmd_add(nombre):
	print("DEBUG: cmd_add llamado con ", nombre)
	tareas = cargar()
	tareas.append({"nombre": nombre, "completada": False})
	guardar(tareas)
	print(f"Añadida: {nombre}")

def main():
	parser = argparse.ArgumentParser(prog="uni-cli", description="Gestiona tus tareas universitarias")
	subparsers = parser.add_subparsers(dest="comando", required=True)

	subparsers.add_parser("list", help="Lista todas las tareas")

	p_add = subparsers.add_parser("add", help="Añadir una tarea")
	p_add.add_argument("nombre", help="Nombre de la tarea")

	args = parser.parse_args()

	if args.comando == "list":
		cmd_list()
	elif args.comando == "add":
		cmd_add(args.nombre)

if __name__ == "__main__":
	main()
