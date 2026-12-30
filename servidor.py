#!/usr/bin/env python3
"""
Servidor local para Juego Chafa Santi.

Uso:
    python servidor.py

Sirve los archivos de esta carpeta en http://localhost:8000
y abre el juego en el navegador predeterminado.
Para detenerlo: Ctrl + C en esta ventana.
"""

import functools
import http.server
import os
import socketserver
import threading
import webbrowser

PUERTO = 8000
CARPETA = os.path.dirname(os.path.abspath(__file__))


def main():
    manejador = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=CARPETA
    )
    # allow_reuse_address para poder reiniciar sin esperar a que el puerto se libere
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PUERTO), manejador) as servidor:
        url = f"http://localhost:{PUERTO}/"
        print("=" * 52)
        print("  Juego Chafa Santi")
        print(f"  Sirviendo en: {url}")
        print("  Para detener el servidor: Ctrl + C")
        print("=" * 52)
        # Abrir el navegador un instante después de arrancar
        threading.Timer(0.6, webbrowser.open, args=(url,)).start()
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido. ¡Gracias por jugar!")


if __name__ == "__main__":
    main()
