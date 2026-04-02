import os
import shutil
import enlighten
import argparse

def main():
    # Configura el parser de argumentos
    parser = argparse.ArgumentParser(description="Limpia carpetas de paquetes (node_modules, dist, build) dentro de un directorio.")
    parser.add_argument("-dir", "--directory", required=True, help="Directorio raíz donde buscar")
    args = parser.parse_args()

    root_dir = args.directory

    # Verificar que el directorio existe
    if not os.path.isdir(root_dir):
        print(f"Error: El directorio '{root_dir}' no existe.")
        return

    # Configurar el spinner 
    manager = enlighten.get_manager()
    pbar = manager.counter(total=None, desc="Cleaning folders", unit="dirs")

    folder_names = ['node_modules', 'dist', 'build']
    found_folders = []

    def clean_pkg_folders(root):
        for dirpath, dirnames, filenames in os.walk(root):
            pbar.update(incr=0, desc=f"Checking: {dirpath}")

            for dirname in list(dirnames):
                if dirname in folder_names:
                    pkg_path = os.path.join(dirpath, dirname)
                    found_folders.append(pkg_path)
                    pbar.update(incr=1, desc=f"Cleaning: {pkg_path}")
                    shutil.rmtree(pkg_path)
                    dirnames.remove(dirname)

    clean_pkg_folders(root_dir)

    # Resultados finales
    print(f"\nTotal folders cleaned: {len(found_folders)}")
    if found_folders:
        print("Cleaned folders:")
        for folder in found_folders:
            print(f"- {folder}")
    else:
        print("No folders found to clean.")

if __name__ == "__main__":
    main()