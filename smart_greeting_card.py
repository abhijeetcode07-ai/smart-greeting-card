def main():
    print("================================")
    print("     SMART GREETING CARD MAKER")
    print("================================\n")

    name = input("What is your name? ").strip().title()
    age = int(input("How old are you? "))
    city = input("Which city are you from? ").strip().title()
    hobby = input("What is your favourite hobby? ").strip().lower()

    card = generate_card(name, age, city, hobby)
    print(card)


def generate_card(name, age, city, hobby):
    future_age = age + 10
    hobby_message = get_hobby_message(hobby)
    border = "=" * 34

    card = (
        f"\n{border}\n"
        f"   GREETING CARD FOR {name.upper()}\n"
        f"{border}\n"
        f"  Name   : {name}\n"
        f"  Age    : {age} years old\n"
        f"  City   : {city}\n"
        f"  Hobby  : {hobby.title()}\n"
        f"{border}\n"
        f"  {hobby_message}\n"
        f"  In 10 years, {name} will be {future_age}!\n"
        f"{border}\n"
    )
    return card


def get_hobby_message(hobby):
    if "read" in hobby:
        return "A book lover — knowledge is power!"
    elif "code" in hobby or "program" in hobby:
        return "A fellow coder — keep building things!"
    elif "music" in hobby or "guitar" in hobby or "piano" in hobby:
        return "A musician — keep making beautiful sounds!"
    elif "game" in hobby or "gaming" in hobby:
        return "A gamer — may your ping always be low!"
    elif "sport" in hobby or "football" in hobby or "cricket" in hobby:
        return "A sports lover — stay active and energized!"
    else:
        return f"Passionate about {hobby} — keep it up!"


main()
