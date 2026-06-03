# Smart VT Course Recommender System

A Python-based intelligent course recommendation tool for Virginia Tech students that uses machine learning (TF-IDF) and SQL filtering to provide personalized course suggestions based on interests, difficulty, workload, subject, and Pathways requirements.

## Project Overview

This system helps VT students discover courses that match their academic interests and degree requirements. It combines SQL filtering with TF-IDF text similarity scoring to generate personalized recommendations based on course content and VT's Pathways general education areas.

## Features

- Personalized Recommendations using TF-IDF similarity
- Multi-Factor Filtering (difficulty, workload, subject, Pathways)
- Pathways Integration for VT general education requirements
- Explanation Text showing why a course was recommended
- Interactive Console UI with guided prompts
- SQLite Database for efficient storage/querying

## Technologies Used

- Python
- SQLite3
- scikit-learn (TF-IDF vectorizer, cosine similarity)
- CSV
- NumPy
- Standard libraries: sqlite3, csv, os

## Project Structure

```
courserecommender/
├── __pycache__/                     # Auto-generated Python cache files
├── __init__.py                      # Marks project as a Python package
│
├── code/                            # All source code
│   ├── main.py                      # Console UI and program entry point
│   ├── recommend.py                 # TF-IDF recommendation engine
│   ├── database.py                  # SQLite database creation & queries
│   └── __init__.py                  # Package initialization for code module
│
├── data/                            # Input data and database files
│   ├── courses.csv                  # Course dataset (input file)
│   └── courses.db                   # Auto-generated SQLite database
│
├── docs/                            # Documentation artifacts & media
│   ├── screenshots/                 # All screenshots of system output
│   │   ├── courses.db_screenshot.png
│   │   ├── option1_output.png
│   │   ├── option1_pathways_output.png
│   │   ├── option_1_prompts_userinput.png
│   │   └── option_2_view_courses.png
│   ├── Course_Recommender_Jahnavi_Khanna.mp4   # Demo video
│   └── .gitkeep                     # Keeps directory in version control
│
├── report/  
    ├── HW14 Personal Programming Project Report_Jahnavi                       # Final report files
│   └── .gitkeep                     # Placeholder for report directory
│
├── README.md                        # Main documentation for installation & usage
└── .gitignore                       # Git ignore rules

```

## Installation and Setup

Prerequisites
- Python 3.7+
- pip package manager

## Step 1: Clone the Repository

```
git clone https://git.cs.vt.edu/kjahnavi21/courserecommender.git
cd courserecommender
```

## Step 2: Install Dependencies

```
pip install scikit-learn numpy
```

## Step 3: Run the Application

❗ You MUST run from the directory above the courserecommender folder.

```
cd ~/CS2104
python3 -m courserecommender.code.main
```

Do NOT run from inside the courserecommender directory.

## How to Use

1. Launch the program:
 
 ❗ You MUST run from the directory above the courserecommender folder.

```
cd ~/CS2104
python3 -m courserecommender.code.main
```

2. Select Option 1: Get Course Recommendations

3. Enter your preferences:

- Interests (e.g., "machine learning data science")
- Difficulty (Easy / Medium / Hard)
- Workload (Low / Medium / High)
- Subject (optional)
- Pathways category (optional, e.g., "2" for Humanities)

4. Choose number of recommendations (1–10)

5. Review the ranked course suggestions with explanations

6. Repeat or exit the program

## Example Usage

### Scenario 1: CS Student interested in AI

#### Input:

- Interests: machine learning artificial intelligence
- Difficulty: Hard
- Workload: High

#### Output:

- CS 4624
- CS 4104 

### Scenario 2: Student seeking Pathways Humanities courses

#### Input:

- Interests: ethics philosophy morality
- Pathways: 2

#### Output:

- PHIL 2125
- HIST 1215

### Scenario 3: Student needing easy writing courses

#### Input:

- Interests: creative writing
- Difficulty: Easy
- Workload: Low
- Subject: English
- Pathways: 1f

#### Output:

- ENGL 1106

## Testing

```
# Test database setup
cd ~/CS2104
python3 -m courserecommender.code.database

# Test recommendation engine
python3 -m courserecommender.code.recommend

# Run full application
python3 -m courserecommender.code.main
```

## Pathways Categories Supported

- 1f:	Foundational Discourse
- 1a:	Advanced/Applied Discourse
- 2:	Critical Thinking in the Humanities
- 3:	Reasoning in the Social Sciences
- 4:	Reasoning in the Natural Sciences
- 5f:	Foundational Quantitative & Computational Thinking
- 5a:	Advanced Quantitative & Computational Thinking
- 6a:	Critique & Practice in the Arts
- 6d:	Critique & Practice in Design


## Learning Objectives Achieved

### Conceptual Understanding

- Learned how content-based recommendation systems work
- Integrated SQL filtering with ML vectorization techniques

### Skill Development

- SQL database management with SQLite
- Machine learning TF-IDF vectorization
- Console UI design
- Modular Python development
- CSV handling and data processing


## Future Enhancements

- User profile saving
- Automated semester schedule builder
- Graphical workload visualizations
- Web app (Flask/Django)
- PDF export of recommendations
- Integration with real VT course catalog API
- Prerequisite checking
- Semester availability filtering

## Author

Jahnavi Khanna (Virginia Tech)

## Acknowledgments

- VT Course Catalog
- VT Pathways Program
- scikit-learn documentation
- ChatGPT (formatting assistance & debugging help)

## Support
For questions or issues:

- Email: kjahnavi21@vt.edu

## Project Status

Status: Active Development 

Latest version includes:

- TF-IDF recommendation engine
- SQL filtering
- Pathways integration
- Console UI
- Similarity scoring

Last Updated: December 2025