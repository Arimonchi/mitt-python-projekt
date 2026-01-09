
print("välkommen!")
print("1.Addera")
print("2.Subtrahera")      

choice = input("Vad vill du göra?:")

a = int( input("Ange nummer a:"))
b = int( input("Ange nummer b:"))

if choice == "1" :
    print("Resultat:", a + b)

elif choice == "2":
    print("Resultat:", a - b)

else :
    print ("Ogiltigt")