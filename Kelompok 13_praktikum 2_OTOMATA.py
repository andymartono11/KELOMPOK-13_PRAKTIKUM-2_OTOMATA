import re

def validasi_input(s):
    """
    Memvalidasi bahwa string hanya terdiri dari huruf (letter) dan digit.
    Himpunan input: (letter + digit)* — kombinasi huruf dan angka, bisa kosong.
    """
    pola = re.compile(r'^[a-zA-Z0-9]*$')
    return bool(pola.match(s))

def adalah_palindrome(s):
    """
    Mengecek apakah string s merupakan palindrome.
    Perbandingan dilakukan case-insensitive.
    """
    s_lower = s.lower()
    return s_lower == s_lower[::-1]

def main():
    print("=" * 50)
    print("   PROGRAM PENGENAL STRING PALINDROME")
    print("   Himpunan Input: (letter + digit)*")
    print("=" * 50)

    while True:
        print("\nMasukkan string (atau ketik 'keluar' untuk berhenti):")
        inputan = input(">> ").strip()

        if inputan.lower() == 'keluar':
            print("\nProgram selesai. Terima kasih!")
            break

        # Validasi himpunan input
        if not validasi_input(inputan):
            print("❌ INPUT TIDAK VALID!")
            print("   String hanya boleh mengandung huruf (a-z, A-Z) dan digit (0-9).")
            continue

        # Cek palindrome
        if inputan == "":
            print("⚠️  String kosong — termasuk palindrome (vacuously true).")
        elif adalah_palindrome(inputan):
            print(f"✅ '{inputan}' adalah PALINDROME")
        else:
            print(f"❌ '{inputan}' BUKAN palindrome")
            print(f"   Balik: '{inputan[::-1]}'")

if __name__ == "__main__":
    main()