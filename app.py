from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
# Add a secret key for flash messages (needed for success banners)
app.secret_key = 'your_super_secret_key_here' 

project_dir = os.path.dirname(os.path.abspath(__file__))
# It then creates a path to 'quiz.db' in that same directory
DATABASE_PATH = os.path.join(project_dir, "quiz.db")

def get_db_connection():
    if not os.path.exists(DATABASE_PATH):
        print(f"ERROR: Database file not found at {DATABASE_PATH}")
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# --- MAIN PAGE ROUTES ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/learn')
def learn(): return render_template('learn.html')

# This route now renders your new action.html page
@app.route('/action')
def take_action(): 
    return render_template('action.html')

@app.route('/about')
def about(): return render_template('about.html')


# =========================================
# QUIZ 1: "HOW TRAPPED ARE YOU?" (Awareness)
# =========================================
@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    if request.method == 'POST':
        try:
            answers = {
                'q1': request.form['q1'], 'q2': request.form['q2'],
                'q3': request.form['q3'], 'q4': request.form['q4'],
                'q5': request.form['q5']
            }
            # Scoring: a=1, b=2, c=3 (Higher score = more trapped)
            score_map = {'a': 1, 'b': 2, 'c': 3}
            total_score = sum(score_map.get(ans, 0) for ans in answers.values())

            if total_score <= 8:
                category = "Mindful User"
            elif total_score <= 12:
                category = "On the Slippery Slope"
            else:
                category = "In the Dopamine Loop"

            conn = get_db_connection()
            conn.execute('INSERT INTO Responses (q1_answer, q2_answer, q3_answer, q4_answer, q5_answer, total_score, category) VALUES (?, ?, ?, ?, ?, ?, ?)',
                         (answers['q1'], answers['q2'], answers['q3'], answers['q4'], answers['q5'], total_score, category))
            conn.commit()
            conn.close()
            return redirect(url_for('results', category=category))
        except Exception as e:
            print(f"Error in Quiz 1: {e}")
            return "An error occurred.", 500

@app.route('/results')
def results():
    category = request.args.get('category')
    advice = {}
    if category == "Mindful User":
        advice = {
            "title": "You're in Good Company", "message": "Congratulations! Your results show you have a balanced, healthy relationship with social media.",
            "next_step": "Use your habits to help others. Check our guide on recognizing digital overload.", "link": url_for('take_action'),
            "chart_data": [55, 45], "chart_labels": ["Feel 'just right'", "Others"]
        }
    elif category == "On the Slippery Slope":
        advice = {
            "title": "You're in the Majority", "message": "You're aware of the pull and likely tried to cut back. You're not alone—44% of teens have tried the same.",
            "next_step": "Visit our 'Learn' page to understand the tricks apps use to hook you.", "link": url_for('learn'),
            "chart_data": [44, 56], "chart_labels": ["Trying to cut back", "Others"]
        }
    else: # In the Dopamine Loop
        advice = {
            "title": "You Are Not Alone", "message": "It's not a personal failing; these apps are designed to be addictive. Over 210 million people feel this pull.",
            "next_step": "Start small. Our 'Break Free' guide has simple 5-minute changes.", "link": url_for('take_action'),
            "chart_data": [33, 67], "chart_labels": ["Feel addicted", "Others"]
        }
    return render_template('results.html', category=category, advice=advice)


# =========================================
# QUIZ 2: "SPOT THE TRAP" (Ethics)
# =========================================
@app.route('/trap_quiz')
def trap_quiz():
    return render_template('trap_quiz.html')

@app.route('/submit_trap_quiz', methods=['POST'])
def submit_trap_quiz():
    if request.method == 'POST':
        try:
            answers = {
                'q1': request.form['q1'], 'q2': request.form['q2'],
                'q3': request.form['q3'], 'q4': request.form['q4'],
                'q5': request.form['q5']
            }
            # Scoring: a=1 (Ethical), b=2 (Passive), c=3 (Unethical)
            score_map = {'a': 1, 'b': 2, 'c': 3}
            total_score = sum(score_map.get(ans, 0) for ans in answers.values())

            if total_score <= 7:
                category = "Digital Ethics Champion"
            elif total_score <= 11:
                category = "Ethical Navigator"
            else:
                category = "Risk-Prone User"

            conn = get_db_connection()
            conn.execute('INSERT INTO TrapResponses (q1_answer, q2_answer, q3_answer, q4_answer, q5_answer, total_score, category) VALUES (?, ?, ?, ?, ?, ?, ?)',
                         (answers['q1'], answers['q2'], answers['q3'], answers['q4'], answers['q5'], total_score, category))
            conn.commit()
            conn.close()
            return redirect(url_for('trap_results', category=category))
        except Exception as e:
            print(f"Error in Quiz 2 (Trap): {e}")
            return "An error occurred.", 500

@app.route('/trap_results')
def trap_results():
    category = request.args.get('category')
    advice = {}
    if category == "Digital Ethics Champion":
        advice = {
            "title": "Digital Ethics Champion!", "message": "Excellent! You consistently demonstrate strong ethical judgment online.",
            # This link is already correct:
            "next_step": "Awesome! Now, inspire others by joining the 7-Day Challenge and sharing your progress.", "link": url_for('take_action'),
            "chart_data": [20, 80], "chart_labels": ["Champions like you", "Others"]
        }
    elif category == "Ethical Navigator":
        advice = {
            "title": "Ethical Navigator", "message": "You generally make good choices, but sometimes the digital landscape can be tricky.",
            # UPDATED: This now points to the solution, not back to 'learn'.
            "next_step": "You're on the right track. Take the next step and join our 7-Day Detox Challenge.", "link": url_for('take_action'),
            "chart_data": [50, 50], "chart_labels": ["Navigators like you", "Others"]
        }
    else: # Risk-Prone User
        advice = {
            "title": "Risk-Prone User", "message": "The digital world presents real challenges, and it seems you might sometimes fall into common traps.",
            # This link is already correct:
            "next_step": "Don't worry, this is the first step. Our 7-Day Detox is the perfect place to start building better habits.", "link": url_for('take_action'),
            "chart_data": [30, 70], "chart_labels": ["Risk-prone users", "Others"]
        }
    return render_template('trap_results.html', category=category, advice=advice)
# =========================================
# NEW: 7-DAY DETOX CHALLENGE
# =========================================

@app.route('/detox_challenge')
def detox_challenge():
    """Renders the registration page for the detox challenge."""
    return render_template('detox.html')

@app.route('/submit_detox', methods=['POST'])
def submit_detox():
    """Handles the detox signup form submission."""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        
        conn = get_db_connection()
        try:
            conn.execute('INSERT INTO DetoxSignups (name, email) VALUES (?, ?)', (name, email))
            conn.commit()
        except sqlite3.IntegrityError:
            # This error happens if the email is NOT UNIQUE (already exists)
            print("Email already in database.")
            pass # We can just pass silently and still send them to success
        finally:
            conn.close()
            
        return redirect(url_for('detox_success'))

@app.route('/detox_success')
def detox_success():
    """Shows a simple 'Thank You' page after signing up."""
    return render_template('detox_success.html')


if __name__ == '__main__':
    app.run(debug=True)
