import courserecommender.code.database as database
import courserecommender.code.recommend as recommend
import os

# Clear the console screen.
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Print the application header.
def print_header():
    print("\n" + "="*80)
    print("🎓 SMART VT COURSE RECOMMENDER SYSTEM 🎓")
    print("="*80)
    print("Find the perfect Virginia Tech courses based on your interests!\n")

# Prompt user for their interests.
def get_user_interests():
    print("What topics or subjects are you interested in?")
    print("(e.g., 'machine learning data science', 'creative writing', 'calculus physics')")
    interests = input("➤ Your interests: ").strip()
    
    if not interests:
        print("⚠️  You must enter at least one interest!")
        return get_user_interests()
    
    return interests

# Prompt user for difficulty preference.
def get_difficulty_preference():
    print("\nWhat difficulty level do you prefer?")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Any (no preference)")
    
    choice = input("➤ Enter number (1-4): ").strip()
    
    difficulty_map = {
        '1': 'Easy',
        '2': 'Medium',
        '3': 'Hard',
        '4': None
    }
    
    return difficulty_map.get(choice, None)

# Prompt user for workload preference.
def get_workload_preference():
    print("\nWhat workload level do you prefer?")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Any (no preference)")
    
    choice = input("➤ Enter number (1-4): ").strip()
    
    workload_map = {
        '1': 'Low',
        '2': 'Medium',
        '3': 'High',
        '4': None
    }
    
    return workload_map.get(choice, None)

# Prompt user for pathway preferences.
def get_pathways_preference():
    print("\nDo you want to filter by a Pathways category?")
    print("Common Pathways categories:")
    print("  1f - Foundational Discourse")
    print("  1a - Advanced/Applied Discourse")
    print("  2  - Critical Thinking in the Humanities")
    print("  3  - Reasoning in the Social Sciences")
    print("  4  - Reasoning in the Natural Sciences")
    print("  5f - Foundational Quantitative and Computational Thinking")
    print("  5a - Advanced Quantitative and Computational Thinking")
    print("  6a - Critique and Practice in the Arts")
    print("  6d - Critique and Practice in Design")
    print("  7  - Critical Analysis of Identity and Equity in the US")
    print("Press Enter to skip")
    
    pathways = input("➤ Pathways category (e.g., '2', '3', '1f'): ").strip()
    
    return pathways if pathways else None

# Prompt user for subject preference.
def get_subject_preference():
    print("\nDo you want to filter by a specific subject?")
    print("(e.g., 'Computer Science', 'Mathematics', 'English')")
    print("Press Enter to skip")
    
    subject = input("➤ Subject: ").strip()
    
    return subject if subject else None

# Prompt user for number of recommendations.
def get_num_recommendations():
    print("\nHow many course recommendations would you like?")
    
    while True:
        try:
            num = int(input("➤ Number (1-10): ").strip())
            if 1 <= num <= 10:
                return num
            else:
                print("⚠️  Please enter a number between 1 and 10.")
        except ValueError:
            print("⚠️  Please enter a valid number.")

# Display the main menu and handle user choices.
def main_menu():
    while True:
        clear_screen()
        print_header()
        
        print("MAIN MENU")
        print("-" * 80)
        print("1. Get Course Recommendations")
        print("2. View All Courses in Database")
        print("3. Exit")
        print("-" * 80)
        
        choice = input("➤ Select an option (1-3): ").strip()
        
        if choice == '1':
            get_recommendations_flow()
        elif choice == '2':
            view_all_courses()
        elif choice == '3':
            print("\n👋 Thank you for using the VT Course Recommender! Good luck with your studies!")
            break
        else:
            print("⚠️  Invalid choice. Please enter 1, 2, or 3.")
            input("\nPress Enter to continue...")

# Handle the recommendation flow.
def get_recommendations_flow():
    clear_screen()
    print_header()
    
    print("COURSE RECOMMENDATION")
    print("-" * 80)
    
    # Gather user preferences
    interests = get_user_interests()
    difficulty = get_difficulty_preference()
    workload = get_workload_preference()
    subject = get_subject_preference()
    pathways = get_pathways_preference()
    num_recs = get_num_recommendations()
    
    # Display user's selections
    print("\n" + "="*80)
    print("YOUR PREFERENCES:")
    print(f"  Interests: {interests}")
    print(f"  Difficulty: {difficulty if difficulty else 'Any'}")
    print(f"  Workload: {workload if workload else 'Any'}")
    print(f"  Subject: {subject if subject else 'Any'}")
    print(f"  Pathways: {pathways if pathways else 'Any'}")
    print(f"  Number of recommendations: {num_recs}")
    print("="*80)
    
    # Get recommendations
    print("\n🔍 Finding the best courses for you...\n")
    recommendations = recommend.get_recommendations(
        user_interests=interests,
        difficulty=difficulty,
        workload=workload,
        subject=subject,
        pathways = pathways,
        recs_num=num_recs
    )
    
    # Display results
    recommend.display_recommendations(recommendations, interests)
    
    # Ask if user wants to try again
    print("\nWhat would you like to do next?")
    print("1. Get new recommendations")
    print("2. Return to main menu")
    
    choice = input("➤ Enter choice (1-2): ").strip()
    
    if choice == '1':
        get_recommendations_flow()

# Display all courses in the database.
def view_all_courses():
    clear_screen()
    print_header()
    
    print("ALL COURSES IN DATABASE")
    print("-" * 80)
    
    courses = database.get_all_courses()
    
    if not courses:
        print("No courses found in database!")
    else:
        for course in courses:
            course_id, name, subject, difficulty, workload, description, pathways = course
            print(f"\n{name} - {subject}")
            print(f"  Difficulty: {difficulty} | Workload: {workload}")
            print(f"  Pathways: {pathways if pathways and pathways != 'None' else 'N/A'}")
            print(f"  {description}")
    
    print("\n" + "-" * 80)
    print(f"Total courses: {len(courses)}")
    
    input("\nPress Enter to return to main menu...")

# Initialize the database if needed.
def initialize_system():
    if not os.path.exists('courserecommender/data/courses.db'):
        print("🔧 Setting up the database for the first time...")
        database.create_database()
        database.load_courses_from_csv()
        print("✅ Database initialized successfully!\n")
        input("Press Enter to continue...")

 
if __name__ == "__main__":
    # Initialize system
    initialize_system()
    
    # Run main menu
    main_menu()