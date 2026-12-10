
# NidusLab PDF Chatbot - Test Report

## 1. Overview

The chatbot was tested using questions from five categories:
- Text-based questions
- Table-based questions
- Figure-based questions
- Calculation-based questions
- Out-of-book questions

A total of 20 test questions were prepared.

## 2. Initial Test Results

The following tests were executed during development.

| Test | Question | Result | Observation |
|---|---|---|---|
| T1 | What is machine learning? | PASS | Returned a relevant textbook definition. |
| TB1 | Difference between ridge and lasso regression | PASS | Correctly explained penalties and feature selection. |
| F1 | Explain Figure 7.1.1 | PASS | Retrieved and explained the decision tree figure. |
| C1 | Calculate house price for 70 m² and 5 years | PASS | Correctly calculated 179.5 thousand dollars. |
| O1 | Who is the president of France? | PASS | Returned the required "I don't know" response with empty sources. |

## 3. Remaining Tests

The other 15 questions were prepared in `test_questions.md`. They still need to be executed and their actual results recorded.

## 4. Known Issues and Error Analysis

### Error 1: Irrelevant Sources

Observation:
Some answers included unrelated retrieved sources.

Reason:
The vector database returned the top five nearest chunks even when some were not directly relevant.

Improvement:
Improve retrieval ranking and return only relevant source metadata.

### Error 2: Incorrect or Incomplete Figure Extraction

Observation:
Some automatically cropped figure images did not contain the complete figure.

Reason:
The textbook contains vector-based diagrams, and caption-based cropping did not always capture the correct area.

Improvement:
Use full-page previews and vision-based descriptions to identify figures.

### Error 3: Irrelevant Sources for Out-of-book Questions

Observation:
The chatbot initially returned unrelated sources for an out-of-book question.

Reason:
The retrieved chunks were included in the response even when the model could not answer.

Improvement:
Added a check to return an empty source list when the answer begins with "I don't know". The out-of-book test was repeated successfully.

## 5. Conclusion

The initial tests show that the chatbot can retrieve textbook information and answer text, table, figure, and calculation questions. It also correctly rejects an out-of-book question.

Further testing is required to complete all 20 test cases.

