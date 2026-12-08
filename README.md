# Task 4 – Recommendation System

**CodSoft Artificial Intelligence Internship**

## Project description
This project is a content-based movie recommendation system. It suggests movies with genres and descriptions similar to a movie selected by the user.

## How it works
1. Reads movie titles, genres and overviews from `data/movies.csv`.
2. Combines genre and overview text into one feature.
3. Converts text into numerical TF-IDF vectors.
4. Uses cosine similarity to find movies with similar content.
5. Displays the top recommendations.

## Technologies
- Python
- Pandas
- Scikit-learn
- TF-IDF
- Cosine similarity

## Project files
```text
Task4_RecommendationSystem/
├── recommendation_system.py
├── requirements.txt
├── README.md
└── data/
    └── movies.csv
```

## Installation
Use Python 3.9 or later. Open a terminal in this folder and run:

```bash
pip install -r requirements.txt
```

## Run the project

Interactive mode:
```bash
python recommendation_system.py
```

Choose a movie directly:
```bash
python recommendation_system.py --title "The Dark Knight"
```

Choose the number of recommendations:
```bash
python recommendation_system.py --title "The Dark Knight" --count 3
```

## Dataset
A small sample movie dataset is included in `data/movies.csv`. You can add more rows using the same columns: `title`, `genres`, and `overview`.

## Note
This is a learning/demo project using a small sample dataset. Recommendations depend on the descriptions and genres in that dataset.

## Internship task
**Task 4: Recommendation System** – Create a system that suggests items based on user preferences using content-based filtering or collaborative filtering.

## Author
Praniti Choudhary
