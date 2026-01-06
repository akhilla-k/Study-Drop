# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Assignment, Submission
from .forms import SubmissionForm, ReviewForm

@login_required
def dashboard(request):
    if request.user.is_staff:  # Teacher
        submissions = Submission.objects.all()
        return render(request, 'teacher_dashboard.html', {
            'submissions': submissions
        })
    else:  # Student
        assignments = Assignment.objects.all()
        submissions = Submission.objects.filter(student=request.user)
        return render(request, 'student_dashboard.html', {
            'assignments': assignments,
            'submissions': submissions
        })

@login_required
def upload_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id)

    if timezone.now() > assignment.deadline:
        return render(request, 'upload_assignment.html', {
            'assignment': assignment,
            'error': 'Deadline passed!'
        })

    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.student = request.user
            submission.save()
            return redirect('dashboard')
    else:
        form = SubmissionForm()

    return render(request, 'upload_assignment.html', {
        'form': form,
        'assignment': assignment
    })

@login_required
def review_assignment(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=submission)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ReviewForm(instance=submission)

    return render(request, 'review_assignment.html', {
        'form': form,
        'submission': submission
    })