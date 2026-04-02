import os
import shutil
import time 
import enlighten
import argparse

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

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

    # Configurar enlighten para mostrar el progreso

    status_format = '{fill} {status} {fill} {stage}'

    manager = enlighten.get_manager()
    pbar = manager.counter(total=None, desc="Counting folders: ", unit="dirs")
    status_bar = manager.status_bar(status_format= status_format, 
                                    stage="Stage: Initialization",
                                    status="Starting...", 
                                    color='black_on_cyan', 
                                    justify=enlighten.Justify.CENTER)
    
    time.sleep(1)

    folder_names = ['node_modules', 'dist', 'build']
    found_folders = []

    def clean_pkg_folders(root):
        for dirpath, dirnames, filenames in os.walk(root):
            
            status_bar.update( stage="Stage: Scanning", status=f"Scanning: {dirpath}")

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
    

    status_bar.update( stage="Stage: Complete", status="Cleanup complete!")
    time.sleep(2)
    status_bar.update(stage="", status="Press any key to exit...")
    input("")
    clear_screen()

if __name__ == "__main__":
    main()