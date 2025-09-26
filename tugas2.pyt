n = int(input("Masukkan jumlah data: "))
data = []

for i in range(1, n + 1):
    angka = int(input(f"Bilangan {i}: "))
    data.append(angka)
print("Data awal:", ", ".join(map(str, data)))

stack_genap = []
stack_ganjil = []

for angka in data:
    if angka % 2 == 0:
        stack_genap.append(angka)  
    else:
        stack_ganjil.append(angka)   

susunan = []

while stack_genap:
    susunan.append(stack_genap.pop(0))   
while stack_ganjil:
    susunan.append(stack_ganjil.pop(0))

print("Susunan genap ganjil:", ", ".join(map(str, susunan)))
