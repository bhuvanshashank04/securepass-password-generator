from django.shortcuts import render
import random
import string


SPECIAL_CHARACTERS = "!@#$%^&*()_-+=<>?"


def generate_password(length, upper, lower, number, special):
    password = []

    if upper:
        password.append(random.choice(string.ascii_uppercase))

    if lower:
        password.append(random.choice(string.ascii_lowercase))

    if number:
        password.append(random.choice(string.digits))

    if special:
        password.append(random.choice(SPECIAL_CHARACTERS))

    all_characters = ""

    if upper:
        all_characters += string.ascii_uppercase

    if lower:
        all_characters += string.ascii_lowercase

    if number:
        all_characters += string.digits

    if special:
        all_characters += SPECIAL_CHARACTERS

    if not all_characters:
        all_characters = (
            string.ascii_letters +
            string.digits +
            SPECIAL_CHARACTERS
        )

    remaining = length - len(password)

    for _ in range(remaining):
        password.append(random.choice(all_characters))

    random.shuffle(password)

    return "".join(password)


def check_strength(length, upper, lower, number, special):

    score = 0

    if length >= 8:
        score += 1

    if length >= 12:
        score += 1

    if upper:
        score += 1

    if lower:
        score += 1

    if number:
        score += 1

    if special:
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    elif score == 5:
        return "Strong"

    return "Very Strong"


def home(request):

    password = ""

    length = 8

    upper = True
    lower = True
    number = True
    special = True

    strength = ""

    if request.method == "POST":

        length = int(request.POST.get("length", 8))

        upper = request.POST.get("uppercase") == "on"
        lower = request.POST.get("lowercase") == "on"
        number = request.POST.get("numbers") == "on"
        special = request.POST.get("special") == "on"

        password = generate_password(
            length,
            upper,
            lower,
            number,
            special
        )

        strength = check_strength(
            length,
            upper,
            lower,
            number,
            special
        )

    context = {
        "password": password,
        "length": length,
        "uppercase": upper,
        "lowercase": lower,
        "numbers": number,
        "special": special,
        "strength": strength,
    }

    return render(request, "index.html", context)