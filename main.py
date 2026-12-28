import string


def check_password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Zayıf"

    elif score <= 4:
        return "Orta"

    else:
        return "Güçlü"


print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

password = input("Şifrenizi giriniz: ")

result = check_password_strength(password)

print("\nŞifre Güvenlik Seviyesi:", result)