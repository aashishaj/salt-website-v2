"""Serve the built Salt website on localhost using only the standard library."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('port', type=int, nargs='?', default=8000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error('Choose a port from 1 to 65535.')
    site = Path(__file__).resolve().parent / 'dist'
    if not (site / 'index.html').is_file():
        parser.error('Could not find dist/index.html. Extract the complete website first.')
    serve = partial(SimpleHTTPRequestHandler, directory=str(site))
    try:
        server = ThreadingHTTPServer(('127.0.0.1', args.port), serve)
    except OSError as exc:
        parser.error(f'{exc}. Try another port, for example preview.py 8080.')
    with server:
        print(f'Open http://127.0.0.1:{args.port}/ in your browser. Stop with Ctrl+C.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('Preview stopped.')


if __name__ == '__main__':
    main()
