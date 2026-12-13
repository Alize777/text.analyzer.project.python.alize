
# =====================================
# TEXT ANALYZER PROJECT
# =====================================


# 1. Read text from a file

def read_text(filename):

    try:
        file = open(filename, "r", encoding="utf-8")
        text = file.read()
        file.close()
        return text

    except FileNotFoundError:
        print("File not found!")
        return ""


# 2. Read words from a file

def read_word_list(filename):

    file = open(filename, "r", encoding="utf-8")
    words = file.read().lower().split()
    file.close()

    return words


# 3. Get words from text

def get_words(text):

    words = []
    word = ""

    for char in text.lower():

        if char.isalpha():
            word += char

        else:
            if word != "":
                words.append(word)
                word = ""

    if word != "":
        words.append(word)

    return words


# 4. Count numbers

def get_numbers(text):

    numbers = []
    number = ""

    for i in range(len(text)):

        char = text[i]

        if char.isdigit():
            number += char

        elif char == "." and number != "":
            if i + 1 < len(text) and text[i + 1].isdigit():
                number += char
            else:
                numbers.append(number)
                number = ""

        else:
            if number != "":
                numbers.append(number)
                number = ""

    if number != "":
        numbers.append(number)

    return numbers


# 5. Check abbreviations

def is_abbreviation(text, position):

    abbreviations = [
        "Dr.", "Mr.", "Mrs.", "Ms.",
        "e.g.", "i.e.", "U.S."
    ]

    for abbreviation in abbreviations:

        start = position - len(abbreviation) + 1

        if start >= 0:

            part = text[start:position + 1]

            if part.lower() == abbreviation.lower():
                return True

    return False


# 6. Split text into sentences

def split_sentences(text):

    sentences = []
    sentence = ""

    i = 0

    while i < len(text):

        char = text[i]

        # Check ellipsis

        if text[i:i + 3] == "...":

            sentence += "..."

            if sentence.strip() != "":
                sentences.append(sentence.strip())

            sentence = ""
            i += 3
            continue

        # Do not split decimal numbers

        if char == "." and i > 0 and i + 1 < len(text):

            if text[i - 1].isdigit() and text[i + 1].isdigit():
                sentence += char
                i += 1
                continue

        # Do not split abbreviations

        if char == "." and is_abbreviation(text, i):

            sentence += char
            i += 1
            continue

        # Protect dots between letters, like U.S.

        if char == "." and i > 0 and i + 1 < len(text):

            if text[i - 1].isalpha() and text[i + 1].isalpha():
                sentence += char
                i += 1
                continue

        # End of sentence

        if char == "." or char == "!" or char == "?":

            if sentence.strip() != "":
                sentences.append(sentence.strip())

            sentence = ""

        else:
            sentence += char

        i += 1

    if sentence.strip() != "":
        sentences.append(sentence.strip())

    return sentences


# 7. Count syllables

def count_syllables(word):

    vowels = "aeiouy"
    count = 0

    word = word.lower()

    for i in range(len(word)):

        if word[i] in vowels:

            if i == 0 or word[i - 1] not in vowels:
                count += 1

    # Remove silent final e

    if word.endswith("e") and not word.endswith("le"):
        count -= 1

    if count < 1:
        count = 1

    return count


# 8. Calculate readability

def calculate_readability(words, sentence_count):

    if len(words) == 0 or sentence_count == 0:
        return 0, 0, 0

    total_syllables = 0

    for word in words:
        total_syllables += count_syllables(word)

    total_words = len(words)

    average_sentence = total_words / sentence_count
    average_syllables = total_syllables / total_words

    # Flesch Reading Ease

    flesch = (
        206.835
        - 1.015 * average_sentence
        - 84.6 * average_syllables
    )

    # Flesch-Kincaid Grade Level

    grade = (
        0.39 * average_sentence
        + 11.8 * average_syllables
        - 15.59
    )

    return total_syllables, flesch, grade


# 9. Find unique words

def get_unique_words(words):

    unique_words = []

    for word in words:

        if word not in unique_words:
            unique_words.append(word)

    return unique_words


# 10. Calculate TTR

def calculate_ttr(words):

    if len(words) == 0:
        return 0

    unique_words = get_unique_words(words)

    ttr = len(unique_words) / len(words) * 100

    return ttr


# 11. Count word frequency

def count_frequency(words, stopwords):

    frequency = {}

    for word in words:

        if word not in stopwords:

            if word in frequency:
                frequency[word] += 1

            else:
                frequency[word] = 1

    return frequency


# 12. Find top five words

def get_top_words(frequency):

    sorted_words = sorted(
        frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_words[:5]


# 13. Find repeated phrases


def get_ngrams(words, n, stopwords):

    phrases = {}

    for i in range(len(words) - n + 1):

        phrase_words = words[i:i + n]

        if not any(word in stopwords for word in phrase_words):

            phrase = " ".join(phrase_words)

            if phrase in phrases:
                phrases[phrase] += 1
            else:
                phrases[phrase] = 1

    repeated_phrases = {}

    for phrase in phrases:

        if phrases[phrase] > 1:
            repeated_phrases[phrase] = phrases[phrase]

    return repeated_phrases

# 14. Sentiment analysis with negation

def sentiment_analysis(text, positive, negative):

    words = get_words(text)

    negations = ["not", "never", "no", "hardly"]

    positive_words = []
    negative_words = []

    score = 0

    for i in range(len(words)):

        word = words[i]

        if word in positive:
            value = 1

        elif word in negative:
            value = -1

        else:
            continue

        # Check the two words before this word

        start = i - 2

        if start < 0:
            start = 0

        negated = False

        for j in range(start, i):

            if words[j] in negations:
                negated = True

        # Change the meaning if there is a negation

        if negated:

            value = value * -1
            phrase = " ".join(words[start:i + 1])

        else:
            phrase = word

        score += value

        if value > 0:
            positive_words.append(phrase)

        else:
            negative_words.append(phrase)

    return positive_words, negative_words, score


# 15. KWIC search

def kwic_search(text, target):

    words = get_words(text)

    results = []

    for i in range(len(words)):

        if words[i] == target.lower():

            start = i - 4
            end = i + 5

            if start < 0:
                start = 0

            if end > len(words):
                end = len(words)

            context = " ".join(words[start:end])

            results.append(context)

    return results


# 16. Get readability level

def get_readability_level(score):

    if score >= 90:
        return "Very Easy"

    elif score >= 80:
        return "Easy"

    elif score >= 70:
        return "Fairly Easy"

    elif score >= 60:
        return "Standard"

    elif score >= 50:
        return "Fairly Difficult"

    elif score >= 30:
        return "Difficult"

    else:
        return "Very Difficult"


# 17. Generate full report

def generate_report(text):

    words = get_words(text)
    sentences = split_sentences(text)

    stopwords = read_word_list("stopwords.txt")
    positive = read_word_list("positive.txt")
    negative = read_word_list("negative.txt")

    unique_words = get_unique_words(words)

    total_words = len(words)
    total_sentences = len(sentences)

    # Count characters

    characters = len(text)

    characters_without_spaces = len(
        text.replace(" ", "").replace("\n", "")
    )

    # Average word length

    total_letters = 0

    for word in words:
        total_letters += len(word)

    if total_words > 0:
        average_word_length = total_letters / total_words
    else:
        average_word_length = 0

    # Average sentence length

    if total_sentences > 0:
        average_sentence_length = total_words / total_sentences
    else:
        average_sentence_length = 0

    # Longest and shortest words

    if total_words > 0:
        longest_word = max(words, key=len)
        shortest_word = min(words, key=len)

    else:
        longest_word = ""
        shortest_word = ""

    # Numbers

    numbers = get_numbers(text)

    # Readability

    syllables, flesch, grade = calculate_readability(
        words, total_sentences
    )

    level = get_readability_level(flesch)

    # Vocabulary richness

    ttr = calculate_ttr(words)

    # Keywords

    frequency = count_frequency(words, stopwords)
    top_words = get_top_words(frequency)

    # Repeated phrases

    bigrams = get_ngrams(words, 2, stopwords)
    trigrams = get_ngrams(words, 3, stopwords)

    # Sentiment

    positive_result, negative_result, score = sentiment_analysis(
        text, positive, negative
    )

    if score > 0:
        tone = "Positive"

    elif score < 0:
        tone = "Negative"

    else:
        tone = "Neutral"

    # Create report

    report = ""

    report += "===== TEXT ANALYSIS REPORT =====\n\n"

    report += "--- STRUCTURAL METRICS ---\n"
    report += "Characters: " + str(characters) + "\n"
    report += "Characters without spaces: " + str(characters_without_spaces) + "\n"
    report += "Total words: " + str(total_words) + "\n"
    report += "Numeric tokens: " + str(numbers) + "\n"
    report += "Unique words: " + str(len(unique_words)) + "\n"
    report += "Sentences: " + str(total_sentences) + "\n"
    report += "Average sentence length: " + str(round(average_sentence_length, 2)) + "\n"
    report += "Average word length: " + str(round(average_word_length, 2)) + "\n"
    report += "Longest word: " + longest_word + "\n"
    report += "Shortest word: " + shortest_word + "\n\n"

    report += "--- READABILITY ---\n"
    report += "Estimated syllables: " + str(syllables) + "\n"
    report += "Flesch Reading Ease: " + str(round(flesch, 2)) + " (" + level + ")\n"
    report += "Flesch-Kincaid Grade Level: " + str(round(grade, 2)) + "\n"
    report += "Type-Token Ratio: " + str(round(ttr, 2)) + "%\n\n"

    report += "--- TOP KEYWORDS ---\n"

    for word, count in top_words:
        report += word + ": " + str(count) + "\n"

    report += "\n--- REPEATED 2-WORD PHRASES ---\n"

    for phrase in bigrams:
        report += phrase + ": " + str(bigrams[phrase]) + "\n"

    report += "\n--- REPEATED 3-WORD PHRASES ---\n"

    for phrase in trigrams:
        report += phrase + ": " + str(trigrams[phrase]) + "\n"

    report += "\n--- SENTIMENT ANALYSIS ---\n"
    report += "Positive signals: " + str(positive_result) + "\n"
    report += "Negative signals: " + str(negative_result) + "\n"
    report += "Sentiment score: " + str(score) + "\n"
    report += "Overall tone: " + tone + "\n"

    # Save report to a file

    file = open("analysis_report.txt", "w", encoding="utf-8")
    file.write(report)
    file.close()

    print("\nReport saved to analysis_report.txt")
    print("\n" + report)


# 18. Show menu

def show_menu(text):

    words = get_words(text)

    while True:

        print("\n===== TEXT ANALYZER MENU =====")

        print("1. Total word count")
        print("2. Unique word count")
        print("3. Average word length")
        print("4. Sentence count")
        print("5. Most frequent words")
        print("6. Longest word")
        print("7. Shortest word")
        print("8. Full report and KWIC")
        print("0. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            print("Total words:", len(words))

        elif choice == "2":

            print("Unique words:", len(get_unique_words(words)))

        elif choice == "3":

            total_letters = 0

            for word in words:
                total_letters += len(word)

            if len(words) > 0:
                average = total_letters / len(words)
                print("Average word length:", round(average, 2))

            else:
                print("No words found.")

        elif choice == "4":

            print("Sentence count:", len(split_sentences(text)))

        elif choice == "5":

            stopwords = read_word_list("stopwords.txt")

            frequency = count_frequency(words, stopwords)

            top_words = get_top_words(frequency)

            print("Most frequent words:")

            for word, count in top_words:
                print(word, "-", count)

        elif choice == "6":

            if len(words) > 0:
                print("Longest word:", max(words, key=len))

            else:
                print("No words found.")

        elif choice == "7":

            if len(words) > 0:
                print("Shortest word:", min(words, key=len))

            else:
                print("No words found.")

        elif choice == "8":

            generate_report(text)

            target = input(
                "\nEnter a word for KWIC search (Enter to skip): "
            )

            if target != "":

                results = kwic_search(text, target)

                if len(results) > 0:

                    print("\nKWIC results:")

                    for result in results:
                        print(result)

                else:
                    print("Word not found.")

        elif choice == "0":

            print("Program finished.")
            break

        else:

            print("Invalid choice. Try again.")


# 19. Start program

def main():

    filename = input("Enter file name: ")

    text = read_text(filename)

    if text == "":
        print("No text to analyze.")
        return

    show_menu(text)


main()
