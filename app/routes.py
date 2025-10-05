from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import BugReport, User, db
from app.ai_severity import predict_severity
from app.email_service import send_bug_email

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def splash():
    return render_template('splash.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'Admin':
        return render_template('dashboard_admin.html')
    elif current_user.role == 'Tester':
        return render_template('dashboard_tester.html')
    else:
        return render_template('dashboard_developer.html')

@main_bp.route('/report_bug', methods=['GET','POST'])
@login_required
def report_bug():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        steps = request.form['steps']
        severity = predict_severity(title, description, steps)
        bug = BugReport(title=title, description=description, steps_to_reproduce=steps,
                        ai_predicted_severity=severity, reporter_id=current_user.id)
        db.session.add(bug)
        db.session.commit()
        flash("Bug reported successfully!", "success")
        return redirect(url_for('main.dashboard'))
    return render_template('bugs/report_bug.html')

@main_bp.route('/assign_bug/<int:bug_id>/<int:developer_id>')
@login_required
def assign_bug(bug_id, developer_id):
    bug = BugReport.query.get_or_404(bug_id)
    dev = User.query.get_or_404(developer_id)
    bug.assignee_id = dev.id
    db.session.commit()
    send_bug_email(dev.email, bug, bug.ai_predicted_severity)
    flash(f"Bug assigned to {dev.username} and email sent.", "info")
    return redirect(url_for('main.dashboard'))
