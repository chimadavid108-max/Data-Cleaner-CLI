# 🧹 Data Cleaner CLI

A command-line tool that parses messy mixed data,
cleans it, applies filters and transformations,
and produces a statistical summary.

## Features
- Parses numbers and strings from raw text
- Deduplicates and normalizes input
- Filter, scale, normalize numbers
- Filter, uppercase, search strings
- Statistical summary: count, mean, range, unique chars

## Structure
```
data_cleaner/
├── main.py
├── config.py
├── exceptions.py
├── core/
│   ├── cleaner.py
│   ├── transformer.py
│   └── summarizer.py
└── ui/
    ├── display.py
    └── cli.py
```
## How to Run
python main.py

## What I Learned
- List, dict, and set comprehensions
- Lambda, map(), filter(), reduce()
- Sorting with keys, any(), all(), zip(), enumerate()
- Deep vs shallow copy
- Functional data pipelines
- Multi-file CLI architecture

