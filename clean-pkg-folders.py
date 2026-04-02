import os
import shutil

folder_names = ['node_modules', 'dist', 'build']

def clean_pkg_folders(root_dir):
    for dirpath, dirnames, filenames in os.walk(root_dir):
        print(f"Checking directory: {dirpath}")
        for dirname in list(dirnames):  # copia para poder modificar dirnames
            print(f"Found folder: {dirname}")
            if dirname in folder_names:
                pkg_path = os.path.join(dirpath, dirname)
                print(f"Removing folder: {pkg_path}")
                shutil.rmtree(pkg_path)  # elimina todo su contenido
                dirnames.remove(dirname)  # evita que os.walk entre después


clean_pkg_folders('/home/leonides/Documentos/Projects')