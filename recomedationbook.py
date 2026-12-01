book_ratings = {
    "Harry Potter and the Philosopher's Stone": [5, 5, 4, 5],
    "The Hobbit":                               [5, 4, 4],
    "The Lord of the Rings":                    [5, 5, 4, 3],
    "Dune":                                     [5, 4, 3, 5],
    "1984":                                     [5, 4, 5],
    "Ender's Game":                             [4, 4, 5],
    "The Girl with the Dragon Tattoo":          [4, 4, 3],
    "Gone Girl":                                [4, 5, 3, 4],
    "And Then There Were None":                 [5, 5, 4],
    "Pride and Prejudice":                      [5, 4, 5, 4],
    "Me Before You":                            [4, 5, 4],
    "The Notebook":                             [3, 4, 4],
    "Atomic Habits":                            [5, 5, 4, 5],
    "Rich Dad Poor Dad":                        [4, 4, 3, 4],
    "The 7 Habits of Highly Effective People":  [4, 4, 5],
    "To Kill a Mockingbird":                    [5, 5, 5, 4],
}

book_genres = {
    "Harry Potter and the Philosopher's Stone": {"Fantasy"},
    "The Hobbit":                               {"Fantasy"},
    "The Lord of the Rings":                    {"Fantasy"},
    "Dune":                                     {"Sci-Fi"},
    "1984":                                     {"Sci-Fi", "Classic"},
    "Ender's Game":                             {"Sci-Fi"},
    "The Girl with the Dragon Tattoo":          {"Mystery"},
    "Gone Girl":                                {"Mystery"},
    "And Then There Were None":                 {"Mystery", "Classic"},
    "Pride and Prejudice":                      {"Romance", "Classic"},
    "Me Before You":                            {"Romance"},
    "The Notebook":                             {"Romance"},
    "Atomic Habits":                            {"Self-Help"},
    "Rich Dad Poor Dad":                        {"Self-Help"},
    "The 7 Habits of Highly Effective People":  {"Self-Help"},
    "To Kill a Mockingbird":                    {"Classic"},
}

def average_rating(book):
    scores = book_ratings[book]
    return sum(scores) / len(scores)


def genre_recommend(genre, top_n=3):
    in_genre = [b for b, g in book_genres.items() if genre in g]
    in_genre.sort(key=average_rating, reverse=True)
    results = [(b, average_rating(b), True) for b in in_genre[:top_n]]

    if len(results) < top_n:
        others = [b for b in book_genres if b not in in_genre]
        others.sort(key=average_rating, reverse=True)
        for b in others[: top_n - len(results)]:
            results.append((b, average_rating(b), False))
    return results

if __name__ == "__main__":
    all_genres = sorted({g for genres in book_genres.values() for g in genres})
    exit_number = len(all_genres) + 1

    print("=" * 50)
    print("   BOOK RECOMMENDATION SYSTEM")
    print("=" * 50)

    while True:
        print("\nChoose a genre:")
        for number, g in enumerate(all_genres, start=1):
            print(f"  {number}. {g}")
        print(f"  {exit_number}. Exit")

        choice = input(f"\nEnter a number (1-{exit_number}): ").strip()

        if choice == str(exit_number):
            print("Goodbye!")
            break

        if not choice.isdigit() or not 1 <= int(choice) <= len(all_genres):
            print(f"Invalid choice. Please enter a number from 1 to {exit_number}.")
            continue

        genre = all_genres[int(choice) - 1]
        print("\n" + "=" * 50)
        print(f"Top 3 {genre} books")
        print("=" * 50)
        for i, (book, avg, exact) in enumerate(genre_recommend(genre), start=1):
            note = "" if exact else "  (related pick)"
            print(f"  {i}. {book}")
            print(f"     avg rating {avg:.2f}{note}")