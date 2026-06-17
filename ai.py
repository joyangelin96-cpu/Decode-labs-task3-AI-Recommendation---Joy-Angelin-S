print("=" * 50)
print("AI SMART RECOMMENDATION ENGINE")
print("=" * 50)

data = {

    "action": [
        "KGF",
        "Leo",
        "Vikram"
    ],

    "comedy": [
        "OK OK",
        "Boss Engira Bhaskaran",
        "DD Returns"
    ],

    "romance": [
        "96",
        "Sita Ramam",
        "Love Today"
    ],

    "horror": [
        "Conjuring",
        "Aranmanai",
        "The Nun"
    ],

    "fantasy": [
        "Harry Potter",
        "Avatar",
        "Lord of the Rings"
    ],

    "cartoon": [
        "Tom and Jerry",
        "Doraemon",
        "Shinchan",
        "Ben 10"
    ],

    "anime": [
        "Naruto",
        "One Piece",
        "Demon Slayer",
        "Attack on Titan"
    ]
}

history = []

while True:

    search = input(
        "\nSearch Category: "
    ).strip().lower()

    if search in data:

        history.append(search)

        print("\n🎯 Recommendations")
        print("-" * 25)

        for item in data[search]:
            print("🎬", item)

    else:

        print("\nCategory Not Found")
        print(
            "Available:"
        )
        print(
            "action, comedy, romance,"
        )
        print(
            "horror, fantasy,"
        )
        print(
            "cartoon, anime"
        )

    print("\n Search History")
    print(history)

    again = input(
        "\nSearch Again? (yes/no): "
    ).lower()

    if again != "yes":
        print(
            "\nThank You For Using AI Smart Recommendation Engine"
        )
        break