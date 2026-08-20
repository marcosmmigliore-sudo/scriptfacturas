import fitz  # PyMuPDF
import os
import sys

# Forzar salida en utf-8 si es posible, aunque quitamos los emojis conflictivos
sys.stdout.reconfigure(encoding='utf-8')

def convertir_pdf_a_png(rutas_pdf, carpeta_salida):
    """
    Convierte todas las páginas de una lista de archivos PDF a imágenes PNG.
    """
    
    # 1. Crear la carpeta de salida si no existe
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)
        print(f"[*] Se creo la carpeta de salida principal: '{carpeta_salida}'")

    for ruta_pdf in rutas_pdf:
        # 2. Verificar si el archivo PDF existe
        if not os.path.exists(ruta_pdf):
            print(f"[X] Error: No se encontro el archivo PDF en la ruta: '{ruta_pdf}'")
            continue

        print(f"\n[-] Abriendo el documento: '{ruta_pdf}'...")
        
        try:
            # 3. Abrir el documento PDF
            documento_pdf = fitz.open(ruta_pdf)
            total_paginas = len(documento_pdf)
            
            print(f"[i] El documento tiene {total_paginas} pagina(s). Procesando...")
            
            # Obtener el nombre del archivo sin extensión para nombrar las imágenes
            nombre_base = os.path.splitext(os.path.basename(ruta_pdf))[0]

            # 4. Iterar sobre cada página
            for numero_pagina in range(total_paginas):
                pagina = documento_pdf.load_page(numero_pagina)
                
                # 5. Renderizar la página a imagen (pixmap)
                # matrix=fitz.Matrix(2, 2) aumenta la resolución al doble (se ve más nítido)
                zoom = fitz.Matrix(2, 2)
                pix = pagina.get_pixmap(matrix=zoom)
                
                # 6. Definir el nombre del archivo de salida
                nombre_archivo = f"{nombre_base}_pagina_{numero_pagina + 1}.png"
                nombre_salida = os.path.join(carpeta_salida, nombre_archivo)
                
                # 7. Guardar la imagen como PNG
                pix.save(nombre_salida)
                print(f"[OK] Guardada: {nombre_salida}")

            # 8. Cerrar el documento
            documento_pdf.close()
            print(f"[*] !Conversion de '{nombre_base}' completada con exito!")

        except Exception as e:
            print(f"[X] Ocurrio un error al procesar el PDF '{ruta_pdf}': {e}")

if __name__ == "__main__":
    # ==========================================
    # CONFIGURACION 
    # ==========================================
    
    archivos_pdf = [
        r"C:\6 robles\6 ROBLES Cotidiano\Tambo\Planos\plano1.pdf",
        r"C:\6 robles\6 ROBLES Cotidiano\Tambo\Planos\plano2.pdf"
    ]
    
    # Carpeta de salida (misma ruta base de los de los PDF para ser ordenados)
    carpeta_destino = r"C:\6 robles\6 ROBLES Cotidiano\Tambo\Planos"
    
    # Iniciar la conversión
    convertir_pdf_a_png(archivos_pdf, carpeta_destino)