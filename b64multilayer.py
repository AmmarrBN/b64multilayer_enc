import base64
import os
import re

def encode_base64(content, layers=1):
    """Encode content dengan multiple base64 layers"""
    encoded = content.encode('utf-8')
    for i in range(layers):
        encoded = base64.b64encode(encoded)
    return encoded.decode('utf-8')

def decode_base64(encoded_content, layers=1):
    """Decode content dengan multiple base64 layers"""
    decoded = encoded_content.encode('utf-8')
    for i in range(layers):
        padding_needed = len(decoded) % 4
        if padding_needed:
            decoded += b'=' * (4 - padding_needed)
        decoded = base64.b64decode(decoded)
    return decoded.decode('utf-8')

def encode_file_to_executable_py(input_file, output_file, layers=1):
    """Encode file menjadi Python executable"""
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        # Encode konten
        encoded_content = encode_base64(content, layers)
        # Buat kode Python yang bisA DI EXEC
        python_code = f'''#!/usr/bin/env python3
# Encoded with {layers} layers base64
# Created By YukiSmall (@nnafis20_)

import base64

def decode_{layers}_layers(encoded_data):
    """Decode {layers} layers base64"""
    decoded = encoded_data.encode('utf-8')
    for i in range({layers}):
        padding_needed = len(decoded) % 4
        if padding_needed:
            decoded += b'=' * (4 - padding_needed)
        decoded = base64.b64decode(decoded)
    return decoded.decode('utf-8')

# Encoded data
encoded_data = """{encoded_content}"""

# Decode dan execute
exec(decode_{layers}_layers(encoded_data))
'''
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(python_code)
        # Make executable (Unix/Linux) wok
        if os.name == 'posix':
            os.chmod(output_file, 0o755)
        print(f"✓ Berhasil di-encode {layers} lapis!")
        print(f"✓ Ukuran: {len(content)} → {len(encoded_content)} karakter")
        print(f"✓ File executable: {output_file}")
        print(f"✓ Cara jalankan: python {output_file} atau ./{output_file}")
    except Exception as e:
        print(f"✗ Error: {e}")

def encode_file_to_simple_py(input_file, output_file, layers=1):
    """Encode file menjadi Python simple (tanpa fungsi decode)"""
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        # Encode konten
        encoded_content = encode_base64(content, layers)
        # Versi One line
        if layers == 1:
            python_code = f'''# Created By YukiSmall (@nnafis20_)
import base64
exec(base64.b64decode("{encoded_content}").decode('utf-8'))
'''
        else:
            # Versi multiple layers
            decode_chain = "base64.b64decode(" * layers + f'"{encoded_content}"' + ")" * layers
            python_code = f'''# Created By YukiSmall (@nnafis20_)
import base64
exec({decode_chain}.decode('utf-8'))
'''
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(python_code)
        # Make executable (Unix/Linux) wok
        if os.name == 'posix':
            os.chmod(output_file, 0o755)
        print(f"✓ Berhasil di-encode {layers} lapis!")
        print(f"✓ File executable: {output_file}")
        print(f"✓ Cara jalankan: python {output_file}")
    except Exception as e:
        print(f"✗ Error: {e}")

def decode_file_auto(input_file, output_file):
    """Decode file dengan auto stop saat bukan base64 valid, hasil langsung jadi script Python"""
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            file_content = f.read()
        print("🔍 Mencoba decode dari 1-10 lapis base64...")
        # Extract base64 dari kode Python
        encoded_content = extract_base64_from_py(file_content)
        if not encoded_content:
            print("✗ Tidak ditemukan base64 dalam file")
            return False
        decoded_content = None
        used_layers = 0

        for layers in range(1, 11):
            try:
                print(f"   Mencoba {layers} lapis...")
                tmp_decoded = decode_base64(encoded_content, layers)
                # Cek layers apa masih base64
                try:
                    base64.b64decode(tmp_decoded.encode('utf-8'), validate=True)
                    still_base64 = True
                except Exception:
                    still_base64 = False

                decoded_content = tmp_decoded
                used_layers = layers

                if not still_base64:
                    print(f"✓ Berhenti di {layers} lapis (sudah bukan base64)")
                    break
            except Exception:
                break
        if decoded_content is None:
            print("✗ Gagal decode file")
            return False

        # Simpan hasil decode yang bisa di exec
        python_code = f'''#!/usr/bin/env python3
# Decoded from {used_layers} lapis base64
# Created By YukiSmall (@nnafis20_)

{decoded_content}
'''
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(python_code)
        # kasih chmod biar bisa dieksekusi di Linux
        if os.name == 'posix':
            os.chmod(output_file, 0o755)
        print(f"✓ Berhasil di-decode {used_layers} lapis!")
        print(f"✓ File executable tersimpan: {output_file}")
        print("💡 Jalankan dengan: python", output_file)
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def extract_base64_from_py(content):
    """Extract base64 string dari kode Python"""
    patterns = [
        r'encoded_data = """([\s\S]*?)"""',
        r'base64\.b64decode\(["\']([A-Za-z0-9+/=]+)["\']\)',
        r'"""([A-Za-z0-9+/=\s]+)"""'
    ]
    for pattern in patterns:
        matches = re.findall(pattern, content)
        for match in matches:
            if len(match) > 100:  # Minimal panjang base64
                return match.strip()
    return None

def get_file_input(prompt):
    """input file dengan validasi"""
    while True:
        file_path = input(prompt).strip()
        if not file_path:
            print("✗ File tidak boleh kosong!")
            continue
        if not os.path.exists(file_path):
            print(f"✗ File '{file_path}' tidak ditemukan!")
            continue
        return file_path

def get_layers_input():
    """input jumlah lapis"""
    while True:
        try:
            layers = input("Jumlah lapis base64 (1-10, default: 1): ").strip()
            if not layers:
                return 1
            layers = int(layers)
            if 1 <= layers <= 10:
                return layers
            else:
                print("✗ Masukkan angka antara 1-10!")
        except ValueError:
            print("✗ Masukkan angka yang valid!")

def get_encode_style():
    """Pilih style encoding"""
    print("\n📝 Pilih style encoding:")
    print("1. Simple (satu baris)")
    print("2. Full (dengan fungsi decode)")

    while True:
        choice = input("Pilihan (1-2, default: 1): ").strip()
        if not choice:
            return "simple"
        if choice in ['1', '2']:
            return "simple" if choice == '1' else "full"
        print("✗ Pilihan tidak valid!")

def show_menu():
    """Banner"""
    print("""
╔══════════════════════════════╗
║      BASE64 MULTI LAYERS     ║
╚══════════════════════════════╝
== Created By YukiSmall (@nnafis20_) ==

1. 📤 Encode to Executable Python
2. 📥 Decode File (auto 1-10 lapis)  
3. ❌ Keluar
""")

def main():
    while True:
        show_menu()
        choice = input("Pilih menu (1-3): ").strip()
        if choice == '1':
            print("\n📤 ENCODE TO EXECUTABLE PYTHON")
            print("-" * 40)
            input_file = get_file_input("File input: ")
            output_file = input("File output (contoh: output.py): ").strip()
            if not output_file.endswith('.py'):
                output_file += '.py'
            layers = get_layers_input()
            style = get_encode_style()
            if style == "simple":
                encode_file_to_simple_py(input_file, output_file, layers)
            else:
                encode_file_to_executable_py(input_file, output_file, layers)
            print(f"\n🎉 File {output_file} siap dijalankan!")
            print("💡 Contoh: python", output_file)
            input("\nTekan Enter untuk kembali ke menu...")
        elif choice == '2':
            print("\n📥 DECODE FILE (AUTO 1-10 LAPIS)")  
            print("-" * 40)
            input_file = get_file_input("File input: ")
            output_file = input("File output (contoh: decoded.py): ").strip()
            if not output_file.endswith('.py'):
                output_file += '.py'
            print("🚀 Memulai auto decode...")
            success = decode_file_auto(input_file, output_file)
            if not success:
                print("\n💡 Tips: File mungkin bukan encoded Python executable")
            input("\nTekan Enter untuk kembali ke menu...")
        elif choice == '3':
            print("👋 Sampai jumpa!")
            break
        else:
            print("✗ Pilihan tidak valid!")
            input("Tekan Enter untuk kembali...")

if __name__ == "__main__":
    main()
