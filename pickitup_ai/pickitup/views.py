from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Issue

def index(request):
    """Home page"""
    total = Issue.objects.count()
    resolved = Issue.objects.filter(status='Resolved').count()
    
    return render(request, 'pickitup/index.html', {
        'total_reports': total,
        'resolved_count': resolved,
    })

def report_issue(request):
    """Report page"""
    if request.method == 'POST':
        # Get data from form
        issue_type = request.POST.get('issue_type')
        location = request.POST.get('location')
        description = request.POST.get('description')
        
        # Save to database
        Issue.objects.create(
            issue_type=issue_type,
            location=location,
            description=description,
            status='Pending'
        )
        
        # Show success message
        messages.success(request, 'Issue reported successfully!')
        
        # Redirect to track page
        return redirect('pickitup:track')
    
    return render(request, 'pickitup/report.html')

def track_issue(request):
    """Track page"""
    issues = Issue.objects.all().order_by('-created_at')
    
    return render(request, 'pickitup/track.html', {
        'issues': issues,
        'total': issues.count(),
        'pending': issues.filter(status='Pending').count(),
        'in_progress': issues.filter(status='In Progress').count(),
        'resolved': issues.filter(status='Resolved').count(),
    })