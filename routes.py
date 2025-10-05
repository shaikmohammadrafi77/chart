from flask import Blueprint, render_template, request
from flask_login import login_required
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.models import BugReport

main_bp = Blueprint('main_bp', __name__)

@main_bp.route('/duplicate_detection', methods=['GET', 'POST'])
@login_required
def duplicate_detection():
    duplicates = []
    threshold = 0.5  # similarity threshold (0.0 - 1.0)

    if request.method == 'POST':
        user_text = request.form['bug_text'].lower()

        # Get all bug reports
        all_bugs = BugReport.query.all()
        if all_bugs:
            bug_texts = [bug.title + " " + bug.description for bug in all_bugs]

            # Create TF-IDF vectors
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform(bug_texts + [user_text])

            # Convert sparse matrix to dense array
            tfidf_dense = tfidf_matrix.toarray()  # type: ignore

            # Compute cosine similarity (user_text vs all bugs)
            similarity_scores = cosine_similarity(
                tfidf_dense[-1].reshape(1, -1),  # 2D
                tfidf_dense[:-1]
            )[0]

            # Collect duplicates above threshold
            for i, score in enumerate(similarity_scores):
                if score >= threshold:
                    duplicates.append((all_bugs[i], round(score*100, 2)))

            # Sort by similarity descending
            duplicates.sort(key=lambda x: x[1], reverse=True)

    return render_template('bugs/duplicate_detection.html', duplicates=duplicates)
