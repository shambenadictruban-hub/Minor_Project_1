
# GroupDNA – WhatsApp Chat Analyzer

## Overview

**GroupDNA – WhatsApp Chat Analyzer** is a Python-based data analysis project designed to extract meaningful insights from exported WhatsApp chat data. The project processes raw conversation logs, transforms unstructured text into structured information, and performs analytical operations to understand communication patterns, user engagement, and messaging behavior.

By leveraging Python and its built-in libraries, the analyzer demonstrates how everyday conversational data can be converted into actionable insights through data preprocessing and statistical analysis.

---

## Objectives

* Develop a structured pipeline for analyzing WhatsApp chat exports.
* Process unstructured text data using Python.
* Extract user-level and conversation-level statistics.
* Identify messaging trends and activity patterns.
* Demonstrate practical applications of data analysis on real-world datasets.

---

## Key Features

* Import and process exported WhatsApp chat files.
* Parse chat data using Regular Expressions (Regex).
* Analyze overall conversation statistics.
* Calculate message count for each participant.
* Identify the most active users.
* Determine peak messaging hours.
* Perform word frequency analysis.
* Generate engagement and activity insights.
* Produce time-based heatmap data using NumPy.

---

## Technology Stack

| Technology               | Purpose                                     |
| ------------------------ | ------------------------------------------- |
| Python                   | Core programming language                   |
| NumPy                    | Numerical computations and heatmap analysis |
| Regular Expressions (re) | Text parsing and pattern matching           |
| Collections              | Efficient frequency counting                |
| Datetime                 | Date and time processing                    |

---

## Project Workflow

```text
WhatsApp Chat Export (.txt)
            │
            ▼
      Data Parsing (Regex)
            │
            ▼
     Data Cleaning & Processing
            │
            ▼
      Feature Extraction
            │
            ▼
     Statistical Analysis
            │
            ▼
   User Activity & Chat Insights
```

---

## Project Structure

```text
GroupDNA-WhatsApp-Chat-Analyzer/
│
├── data/
│   └── sample_chat.txt
│
├── notebook/
│   └── GroupDNA.ipynb
│
├── images/
│   ├── heatmap.png
│   └── analysis_output.png
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Analysis Performed

The project performs multiple analytical operations, including:

* Total number of messages
* Participant-wise message count
* Most active users
* Hourly messaging trends
* Word frequency distribution
* User engagement analysis
* Time-based communication patterns
* Chat activity heatmap generation

---

## Learning Outcomes

This project provided practical experience in:

* Working with unstructured textual datasets
* Data parsing using Regular Expressions
* Data preprocessing techniques
* Python-based analytical programming
* Pattern recognition and statistical analysis
* Transforming raw datasets into meaningful insights

---

## Future Scope

The project can be extended with additional analytical capabilities, including:

* Sentiment Analysis using Natural Language Processing (NLP)
* Interactive dashboards using Streamlit
* Word Cloud visualization
* Emoji usage analysis
* Media and URL analytics
* Machine Learning–based user behavior prediction
* Automated report generation
* Interactive visualizations using Plotly

---

## Getting Started

### Prerequisites

* Python 3.10 or above
* NumPy

### Installation

```bash
git clone https://github.com/your-username/GroupDNA-WhatsApp-Chat-Analyzer.git
cd GroupDNA-WhatsApp-Chat-Analyzer
pip install -r requirements.txt
```

### Usage

1. Export a WhatsApp chat **without media**.
2. Place the exported `.txt` file inside the project directory.
3. Run the notebook or Python script.
4. View the generated analytics and insights.

---

## Sample Output

The analyzer provides insights such as:

* Total Messages
* Active Participants
* Peak Chat Hours
* Most Frequently Used Words
* User Activity Statistics
* Time-based Heatmap

*(Add screenshots of your outputs in the `images/` folder and reference them here.)*

---

## Applications

* Communication Pattern Analysis
* Social Network Analysis
* Community Engagement Monitoring
* Educational Data Analytics
* Data Science Learning Projects

---

## Author

**Sham**

Bachelor of Engineering – Computer Science & Engineering

Interested in **Artificial Intelligence, Machine Learning, Data Science, Python Development, and Intelligent Systems.**

---

## License

This project is developed for educational and learning purposes. It may be freely used and modified with appropriate attribution.

---

## Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

Feedback, suggestions, and contributions are always welcome.
