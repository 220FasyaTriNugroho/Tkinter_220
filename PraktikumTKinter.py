import tkinter as tk
import tkinter.messagebox as msg

top = tk.Tk()
top.title("Prediksi Prodi Pilihan")
top.geometry("400x500")
top.configure(bg="light blue")

# Judul Aplikasi 
judul = tk.Label(top, text="Aplikasi Prediksi Prodi Pilihan", bg="light blue")
judul.pack(pady=10)

# Frame untuk Input Nilai
frame_input = tk.Frame(top, bg="light blue")
frame_input.pack(pady=10)

# Membuat 10 input nilai
entries = []
for i in range(1, 11):
    label = tk.Label(frame_input, text=f"Nilai {i}:", bg="light blue")
    label.grid(row=i, column=0, padx=5, pady=5, sticky="w")

    entry = tk.Entry(frame_input, bd=3)
    entry.grid(row=i, column=1, padx=5, pady=5)
    entries.append(entry)

def tampilkannama():
    msg.showinfo("Hasil Prediksi", "Prodi: Teknologi Informasi")

# Tombol Hasil Prediksi
tombolNama = tk.Button(top, text="Hasil Prediksi", command=tampilkannama,
                       bg="navy", fg="white")
tombolNama.pack(pady=20)

top.mainloop()
