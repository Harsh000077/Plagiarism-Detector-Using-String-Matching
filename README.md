Plagiarism Detector Using String Matching Algorithms



Overview



This project is a DSA-based Plagiarism Detector that compares two text documents and finds matching content using string matching algorithms. It calculates similarity percentage and generates a simple plagiarism report.



Features



\- File-based document input

\- Text preprocessing (cleaning + tokenization)

\- Naive String Matching

\- KMP Algorithm

\- Rabin-Karp Algorithm

\- Similarity percentage calculation

\- Matched content detection

\- Report generation (text file)



DSA Concepts Used



\- Strings

\- Arrays (Lists)

\- Hashing

\- Pattern Matching

\- KMP Algorithm

\- Rabin-Karp Algorithm

\- File Handling



Project Structure



Plagiarism-Detector-String-Matching/

│

├── documents/

│   ├── original.txt

│   └── submitted.txt

│

├── reports/

│   └── report.txt

│

├── main.py

├── README.md

└── requirements.txt



How It Works



1\. Read both documents

2\. Clean and preprocess text

3\. Split into sentences

4\. Apply string matching algorithms

5\. Find matching sentences

6\. Calculate similarity percentage

7\. Generate final report



Installation



git clone <repo-url>

cd Plagiarism-Detector-String-Matching

pip install -r requirements.txt



Run Project



python main.py



Sample Output



Similarity : 66.67%



Matched Sentences:

\- python is widely used for software development

\- data structures are important in computer science



Report saved successfully



Future Improvements



\- PDF/DOCX support

\- Better AI-based detection

\- Web interface

\- Semantic similarity



Learning Outcomes



\- String matching algorithms (KMP, Rabin-Karp)

\- File handling in Python

\- Basic plagiarism detection logic

\- DSA implementation in real project



Author



Harsh Kolte

