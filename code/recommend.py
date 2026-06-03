from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from . import database

# This function generates personalized course recommendations based on user interests
# and optional filters (difficulty, workload, subject, pathways). It first retrieves
# filtered courses from the SQL database, then applies TF-IDF vectorization to compare
# course descriptions with the user’s interests. Cosine similarity scores determine
# how closely each course matches the user's input. Results are sorted by similarity
# and returned as a ranked list of the top N recommendations.
def get_recommendations(user_interests, difficulty = None, workload = None, subject = None, pathways = None, recs_num = 5):

    # Filter courses using SQL based on user preferences
    filtered_courses = database.filter_courses(
        difficulty = difficulty,
        workload = workload,
        subject = subject,
        pathways = pathways
    )
    if not filtered_courses:
        print("No courses match your filters!")
        return []
    
    # Extract course descriptions
    course_ids = [course[0] for course in filtered_courses]
    course_names = [course[1] for course in filtered_courses]
    subjects = [course[2] for course in filtered_courses]
    difficulties = [course[3] for course in filtered_courses]
    workloads = [course[4] for course in filtered_courses]
    descriptions = [course[5] for course in filtered_courses]
    pathways_list = [course[6] for course in filtered_courses]

    # Use TF-IDF to vectorize descriptions and user interests
    vectorizer = TfidfVectorizer(stop_words = 'english', lowercase = True)

    # Combine user interests with course descriptions for vectorization
    all_texts = [user_interests] + descriptions
    tfidf_matrix = vectorizer.fit_transform(all_texts)

    # Calculate cosine similarity between user interests and each course
    user_vector = tfidf_matrix[0:1]
    course_vectors = tfidf_matrix[1:]
    similarity_scores = cosine_similarity(user_vector, course_vectors)[0]

    # Combine course data with similarity scores
    results = []
    for i, score in enumerate(similarity_scores):
          results.append((
            course_ids[i],
            course_names[i],
            subjects[i],
            difficulties[i],
            workloads[i],
            descriptions[i],
            pathways_list[i],
            score
        ))
          
    # Sort by similarity score (highest first)
    results.sort(key=lambda x: x[7], reverse=True)
    
    # Return top N recommendations
    return results[:recs_num]

# This function creates a human-readable explanation for why a course was recommended.
# It compares the user’s interest keywords to the course description and reports which
# keywords matched. If none matched, it instead displays the similarity score as the
# reason for recommendation.
def explain_recommendation(course_name, user_interests, description, similarity_score):
     keywords = user_interests.lower().split()
     matching_keywords = []
     description_lower = description.lower()

     for keyword in keywords:
          if keyword in description_lower:
               matching_keywords.append(keyword)
     if matching_keywords:
          keywords_str = ", ".join(matching_keywords[:3])
          return f"Matches your interests: {keywords_str}"
     else:
          return f"Related to your search (similarity: {similarity_score:.2f})"

# This function prints the recommended courses in a clean, readable format for the user.
# It shows each course’s basic information—name, subject, difficulty, workload, Pathways,
# description—and includes the explanation text and similarity score. It handles the case
# where no recommendations were found.    
def display_recommendations(recommendations, user_interests):
     if not recommendations:
          print("\nNo recommendations found. Try adjusting your filters or interests.")
          return
     print("\n" + "="*80)
     print("RECOMMENDED VT COURSES FOR YOU")
     print("="*80)

     for i, rec in enumerate(recommendations, 1):
          course_id, course_name, subject, difficulty, workload, description, pathways, score = rec
          print(f"\n{i}. {course_name} - {subject}")
          print(f"   Difficulty: {difficulty} | Workload: {workload} | Pathways: {pathways if pathways and pathways != 'None' else 'N/A'}")
          print(f"   Description: {description}")
          print(f"   {explain_recommendation(course_name, user_interests, description, score)}")
          print(f"   Similarity Score: {score:.3f}")
     print("\n" + "="*80)

# Test function
if __name__ == "__main__":
    print("Testing recommendation engine...\n")
    
    # Test 1: Student interested in AI and machine learning
    print("Test 1: Student interested in 'machine learning artificial intelligence'")
    recs = get_recommendations("machine learning artificial intelligence", recs_num=3)
    display_recommendations(recs, "machine learning artificial intelligence")
    
    # Test 2: Student looking for easy writing courses
    print("\n\nTest 2: Student interested in 'writing creative' with Easy difficulty")
    recs = get_recommendations("writing creative", difficulty="Easy", recs_num=3)
    display_recommendations(recs, "writing creative")
    
    # Test 3: Student interested in data structures
    print("\n\nTest 3: Student interested in 'data structures algorithms'")
    recs = get_recommendations("data structures algorithms", recs_num=3)
    display_recommendations(recs, "data structures algorithms")