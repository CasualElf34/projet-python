import os
import sys


def _ensure_project_root_in_path():
	root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
	if root not in sys.path:
		sys.path.insert(0, root)


def main():
	_ensure_project_root_in_path()
	try:
		from ui import hui
	except Exception as e:
		print("Impossible d'importer l'interface utilisateur :", e)
		raise

	hui.run()


if __name__ == "__main__":
	main()
