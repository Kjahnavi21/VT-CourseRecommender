import sqlite3
import csv
import os

# Create the SQLite database and courses table.
def create_database():
    conn = sqlite3.connect('courserecommender/data/courses.db')
    cursor = conn.cursor()
    # Create courses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            subject TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            workload TEXT NOT NULL,
            description TEXT NOT NULL,
            pathways TEXT 
        )
    ''')
    conn.commit()
    conn.close()
    print("Database created successfully!")

# Load courses from csv file into the database. 
def load_courses_from_csv(csv_file = 'courserecommender/data/courses.csv'):
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found!")
        return
    
    conn = sqlite3.connect('courserecommender/data/courses.db')
    cursor = conn.cursor()

    # Clear existing data
    cursor.execute('DELETE FROM courses')
    
    # Read CSV and insert data
    with open(csv_file, 'r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        courses_added = 0
        
        for row in csv_reader:
            cursor.execute('''
                INSERT INTO courses (course_name, subject, difficulty, workload, description, pathways)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                row['course_name'],
                row['subject'],
                row['difficulty'],
                row['workload'],
                row['description'],
                row.get('pathways', 'None')
            ))
            courses_added += 1
    
    conn.commit()
    conn.close()
    print(f"Loaded {courses_added} courses into the database!")

# Retreive all courses from the database.
def get_all_courses():
    conn = sqlite3.connect('courserecommender/data/courses.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM courses')
    courses = cursor.fetchall()
    conn.close()
    return courses

# Filter courses based on uder preferences.
def filter_courses(difficulty = None, workload = None, subject = None, pathways = None):
    conn = sqlite3.connect('courserecommender/data/courses.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM courses WHERE 1=1'
    params = []
    
    if difficulty:
        query += ' AND difficulty = ?'
        params.append(difficulty)
    
    if workload:
        query += ' AND workload = ?'
        params.append(workload)
    
    if subject:
        query += ' AND subject = ?'
        params.append(subject)
    
    if pathways:
        query += ' AND pathways = ?'
        params.append(pathways)
    
    cursor.execute(query, params)
    courses = cursor.fetchall()
    
    conn.close()
    return courses

# Test function
if __name__ == "__main__":
    print("Setting up database...")
    create_database()
    load_courses_from_csv()
    
    print("\nTesting: Getting all courses...")
    all_courses = get_all_courses()
    print(f"Total courses in database: {len(all_courses)}")
    
    print("\nTesting: Filtering by difficulty='Easy'...")
    easy_courses = filter_courses(difficulty='Easy')
    print(f"Found {len(easy_courses)} easy courses")
    
    print("\nDatabase setup complete!")