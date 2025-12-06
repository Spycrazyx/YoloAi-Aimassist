import base64
import zlib
import sys

def obfuscate_file(input_file, output_file):
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            code = f.read()
        # Compress the code with zlib and then encode with base64
        compressed = zlib.compress(code.encode('utf-8'))
        encoded = base64.b64encode(compressed).decode('utf-8')
        # Create minimal obfuscated code with decoder
        obfuscated_code = f"import base64,zlib;exec(zlib.decompress(base64.b64decode('{encoded}')).decode('utf-8'))"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(obfuscated_code)
        print(f"Obfuscated code written to {output_file}")
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found")
    except Exception as e:
        print(f"Error during obfuscation: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python obfuscate.py <input_file> <output_file>")
    else:
        obfuscate_file(sys.argv[1], sys.argv[2])