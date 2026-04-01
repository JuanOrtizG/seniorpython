def read_text_file(file_path):
    """
    Lee y muestra el contenido de un archivo de texto simple.
    """
    try:
        # Abrimos el archivo en modo lectura ('r') con codificación UTF-8
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            print(f"--- Contenido de '{file_path}' ---")
            print(content)
            print("-" * (len(file_path) + 18))
            return content
    except FileNotFoundError:
        print(f"Error: El archivo '{file_path}' no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error inesperado al leer el archivo: {e}")

if __name__ == "__main__":
    # Nombre del archivo que queremos leer
    archivo_ejemplo = "ejemplo.txt"
    read_text_file(archivo_ejemplo)
