import secrets
import string

print("Bienvenue dans le gestionnaire de mots de passe !")

lowers = string.ascii_lowercase

uppers = string.ascii_uppercase

numbers = string.digits

symbols = string.punctuation

alphabet = lowers + uppers + numbers + symbols

try:
    pwd_length = int(input("Saisissez le nombre de caractères de votre MOT DE PASSE : "))

except ValueError:
    print("Vous devez saisir un NOMBRE.")
    exit()

password = ''.join(secrets.choice(alphabet) for i in range(pwd_length))  

print(password)