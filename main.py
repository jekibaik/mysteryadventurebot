import time


def dramatic_print(text: str, delay: float = 0.5) -> None:
    for line in text.split("\n"):
        print(line)
        time.sleep(delay)


def main() -> None:
    nyawa = 100
    dramatic_print("\n=== THE MYSTERY ADVENTURE BOT ===\n")
    dramatic_print("Malam gelap menelan kota saat kamu berdiri di persimpangan antara dua jalur yang menyeramkan.")
    dramatic_print("Pilih jalanmu: 'Lembah Coding' atau 'Gunung Bug'.")

    pilihan = input("Masukkan pilihanmu: ").strip().lower()

    if pilihan == "lembah coding":
        dramatic_print("\nKamu menyusuri Lembah Coding yang berkabut. Suara tuts keyboard terdengar samar di kejauhan.")
        dramatic_print("Tiba-tiba, bayangan kodemu berubah menyeramkan dan makhluk bug mulai menyerang.")
        nyawa -= 20
        dramatic_print(f"Saat kamu berlari, nyawamu tersisa: {nyawa}")
        dramatic_print("Kamu berhasil selamat dari jebakan bug, tetapi luka-lukamu masih terasa.")
    elif pilihan == "gunung bug":
        dramatic_print("\nKamu mendaki Gunung Bug yang curam, ditemani suara eror yang menggema di setiap tikungan.")
        dramatic_print("Angin dingin berbisik, tetapi kamu menemukan jalan keluar yang sempit.")
        dramatic_print(f"Kamu berhasil melewatinya dengan hati-hati. Nyawamu tetap: {nyawa}")
        dramatic_print(f"Saat fajar menyingsing, kamu keluar dari kegelapan dengan nyawa: {nyawa}")
    else:
        dramatic_print("\nPilihan itu tidak ada di peta misteri. Jalan yang salah membuatmu tersesat.")
        nyawa -= 20
        dramatic_print(f"Nyawamu berkurang 20 karena kesalahan: {nyawa}")
        dramatic_print("Kamu akhirnya menemukan kembali jejakmu, tapi malam semakin pekat.")

    if nyawa <= 0:
        dramatic_print("\nNyawamu habis. Misteri ini terlalu gelap untuk dilalui lagi...")
    else:
        dramatic_print("\nKau masih hidup, dan misteri malam ini hanya baru saja dimulai.")


if __name__ == "__main__":
    main()

