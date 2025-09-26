kata = input("Masukkan kata: ")
stack = []

for huruf in kata:
    stack.append(huruf)

kata_terbalik = ""
while stack:
    kata_terbalik += stack.pop()

if kata == kata_terbalik:
    print("Kata tersebut adalah palindrom.")
else:
    print("Kata tersebut bukan palindrom.")
