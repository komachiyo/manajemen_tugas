import datetime

# List untuk menyimpan data tugas
tugas_list = []
counter_id = 1   # ID otomatis


# ---------------------------
# 1. Tambah Tugas
# ---------------------------
def tambah_tugas():
    global counter_id

    judul = input("Judul tugas : ")
    deadline = input("Deadline (YYYY-MM-DD) : ")
    prioritas = input("Prioritas (Rendah/Sedang/Tinggi) : ")
    status = "Belum Selesai"

    tugas = {
        "id": counter_id,
        "judul": judul,
        "deadline": deadline,
        "prioritas": prioritas,
        "status": status
    }

    tugas_list.append(tugas)
    counter_id += 1

    print("\n✔ Tugas berhasil ditambahkan!\n")


# ---------------------------
# 2. Lihat Tugas
# ---------------------------
def lihat_tugas():
    if not tugas_list:
        print("\nTidak ada tugas.\n")
        return

    print("\n=== DAFTAR TUGAS ===")

    # urutkan berdasarkan deadline
    sorted_tasks = sorted(tugas_list, key=lambda x: x["deadline"])

    for t in sorted_tasks:
        print(f"""
ID: {t['id']}
Judul: {t['judul']}
Deadline: {t['deadline']}
Prioritas: {t['prioritas']}
Status: {t['status']}
---------------------------""")


# ---------------------------
# 3. Edit Tugas
# ---------------------------
def edit_tugas():
    lihat_tugas()
    task_id = input("Masukkan ID tugas yang ingin diedit: ")

    # cari tugas berdasarkan ID
    task = next((t for t in tugas_list if str(t["id"]) == task_id), None)

    if not task:
        print("\n❌ Tugas tidak ditemukan.\n")
        return

    print("\nKosongkan jika tidak ingin mengubah.\n")

    new_judul = input(f"Judul ({task['judul']}): ") or task['judul']
    new_deadline = input(f"Deadline ({task['deadline']}): ") or task['deadline']
    new_prioritas = input(f"Prioritas ({task['prioritas']}): ") or task['prioritas']
    new_status = input(f"Status ({task['status']}) [Selesai/Belum Selesai]: ") or task['status']

    task['judul'] = new_judul
    task['deadline'] = new_deadline
    task['prioritas'] = new_prioritas
    task['status'] = new_status

    print("\n✔ Tugas berhasil diperbarui!\n")


# ---------------------------
# 4. Hapus Tugas
# ---------------------------
def hapus_tugas():
    lihat_tugas()
    task_id = input("Masukkan ID tugas yang ingin dihapus: ")

    konfirm = input("Yakin ingin menghapus? (y/n): ")
    if konfirm.lower() != "y":
        print("❌ Dibatalkan.\n")
        return

    global tugas_list
    tugas_list = [t for t in tugas_list if str(t["id"]) != task_id]

    print("✔ Tugas berhasil dihapus.\n")


# ---------------------------
# 5. Ringkasan
# ---------------------------
def ringkasan():
    today = datetime.date.today()
    week_start = today - datetime.timedelta(days=today.weekday())
    week_end = week_start + datetime.timedelta(days=6)

    pending = sum(1 for t in tugas_list if t["status"] == "Belum Selesai")

    # tugas selesai dalam minggu ini
    done = sum(
        1 for t in tugas_list
        if t["status"] == "Selesai" and week_start <= datetime.date.fromisoformat(t["deadline"]) <= week_end
    )

    print("\n=== RINGKASAN TUGAS ===")
    print(f"Tanggal Hari Ini           : {today}")
    print(f"Tugas Tertunda             : {pending}")
    print(f"Tugas Selesai Minggu Ini   : {done}")
    print("===========================\n")


# ---------------------------
# 6. Menu
# ---------------------------
def menu():
    while True:
        print("""
=============================
  📋 MENU MANAJEMEN TUGAS
=============================
1. Lihat Ringkasan
2. Lihat Semua Tugas
3. Tambah Tugas
4. Edit Tugas
5. Hapus Tugas
6. Keluar
""")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            ringkasan()
        elif pilihan == "2":
            lihat_tugas()
        elif pilihan == "3":
            tambah_tugas()
        elif pilihan == "4":
            edit_tugas()
        elif pilihan == "5":
            hapus_tugas()
        elif pilihan == "6":
            print("Keluar...")
            break
        else:
            print("❌ Pilihan tidak valid.")


# ---------------------------
# 7. Main
# ---------------------------
if __name__ == "__main__":
    menu()
