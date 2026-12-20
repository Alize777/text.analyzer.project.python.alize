# Text Analyzer

## Talaibekova Alize
## GROUP 25-9
## Teacher: Zhenishbek Orozakhunov

**Text Analyzer** is a Python program for text analysis. It helps users study text structure, find frequently used words and phrases, evaluate reading difficulty and identify the emotional tone of a text.

## Project Demo

You can watch the project presentation and demonstration video here:

[Presentation](https://docs.google.com/presentation/d/1o13MndY5Gx9wdZ01wdkJOMO73MGhiZsK/edit?slide=id.p19#slide=id.p19)

[VIDEO](https://drive.google.com/drive/folders/1WjNp2-N0C_O7MlA15GnajkcBsx3rFl4n?usp=drive_link)

## Project Features

### 1. Text Analysis
- Counting the total number of words.
- Counting unique words.
- Counting sentences.
- Counting characters with and without spaces.
- Calculating average word and sentence length.
- Finding the longest and shortest words.
- Detecting numbers in the text.

### 2. Readability Analysis
- Estimating the number of syllables.
- Calculating the Flesch Reading Ease score.
- Calculating the Flesch-Kincaid Grade Level.
- Determining the reading difficulty level.

### 3. Word Analysis
- Calculating word frequency.
- Displaying the five most frequently used words.
- Measuring lexical diversity using Type-Token Ratio (TTR).
- Finding repeated two-word and three-word phrases.

### 4. Sentiment Analysis
- Finding positive words.
- Finding negative words.
- Recognizing some negation words, such as `not`, `never`, `no` and `hardly`.
- Determining the overall emotional tone: Positive, Negative or Neutral.

### 5. KWIC Search

KWIC (Key Word in Context) allows users to find a specific word and see its context — up to four words before and after it.

### 6. Report Generation

The program automatically generates a complete report with analysis results and saves it to the `analysis_report.txt` file.

## Project Structure

```text
text.analyzer/
│
├── main.py
├── article_input.txt
├── stopwords.txt
├── positive.txt
├── negative.txt
└── analysis_report.txt
```

- `main.py` — the main Python program code.
- `article_input.txt` — the text that needs to be analyzed.
- `stopwords.txt` — a list of words excluded from word frequency and repeated phrase analysis.
- `positive.txt` — a list of positive words.
- `negative.txt` — a list of negative words.
- `analysis_report.txt` — the file containing the generated report.

## Screenshots from Project (Demonstration)

### Sentence Count

This screenshot shows how the program counts the total number of sentences in the input text.

<img width="535" height="292" alt="image" src="https://github.com/user-attachments/assets/b6376fb1-bb76-424f-9f91-dca5d0a3b224" />

### Full Text Analysis Report

This screenshot shows the complete text analysis report, including structural metrics, readability scores, top keywords, repeated phrases and sentiment analysis.

<img width="553" height="686" alt="image" src="https://github.com/user-attachments/assets/0463367e-fc4c-41f4-8e8d-3a9874b0c18b" />

### Full Report and KWIC

This option generates a complete text analysis report, including text statistics, readability scores, word frequency, repeated phrases and sentiment analysis.

It also provides KWIC (Key Word in Context) search, which allows users to find a specific word and see up to four words before and after it.

The report is automatically saved to `analysis_report.txt`.

<img width="436" height="317" alt="image" src="https://github.com/user-attachments/assets/f3d84e05-b45a-422d-907d-4fb3ca13e659" />

## Requirements

- Python 3
- A code editor (for example, Visual Studio Code)

No external libraries are required to run the program.

## How to Run the Project

1. Download or clone the repository.
2. Open the project folder in Visual Studio Code.
3. Make sure all required text files are in the same folder as `main.py`.
4. Open the terminal and navigate to the project folder.
5. Run the program:

```bash
python3 main.py
```

6. Enter the name of the text file:

```text
article_input.txt
```

7. Use the menu to select the desired type of analysis.

## Program Menu

| Command | Action |
|---|---|
| 1 | Total word count |
| 2 | Unique word count |
| 3 | Average word length |
| 4 | Sentence count |
| 5 | Most frequent words |
| 6 | Longest word |
| 7 | Shortest word |
| 8 | Full report and KWIC |
| 0 | Exit |

## Challenges (Learnt New Topics)

During this project, I learned many new Python concepts.

Some of the challenges I faced:

- Working with text files.
- Using functions to organize the code.
- Working with lists, dictionaries and sets.
- Counting word frequency.
- Using regular expressions.
- Calculating text readability.
- Implementing sentiment analysis.
- Saving analysis results into a separate file.

This project helped me improve my problem-solving and programming skills.

## Algorithms

**Data structures used in my project:**

- Lists — to store words and sentences.
- Dictionaries — to count word frequency.
- Sets — to find unique words and remove duplicates.

**Main algorithms:**

1. Word Counting — counts the total number of words.
2. Unique Word Counting — finds unique words using sets.
3. Word Frequency — counts how often each word appears.
4. Readability Analysis — calculates Flesch Reading Ease and Flesch-Kincaid scores.
5. Sentiment Analysis — identifies positive and negative words.
6. KWIC Search — finds a keyword and displays its surrounding context.
7. Report Generation — saves the analysis results into a text file.

## Improvements

In the future, I would like to improve my project by:

- Adding a graphical user interface.
- Supporting more languages.
- Improving sentiment analysis.
- Adding visual charts and statistics.
- Supporting more text file formats.

## Output

After selecting the full analysis option, the program:

- Displays the results in the terminal.
- Creates a detailed text report.
- Saves the report to `analysis_report.txt`.

## Conclusion

Text Analyzer helped me improve my Python programming skills and learn more about text processing.

During this project, I practiced working with files, functions, data structures and text analysis algorithms.

I am happy with the result because I created a program that combines different text analysis features in one project.

## Author

**Talaibekova Alize**
