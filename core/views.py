from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Avg, Count
import json
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm, InterviewForm
from .models import Interview, InterviewResult, Question, Profile

# Create your views here.

def home(request):
    return render(request, 'core/home.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            if hasattr(user, 'profile'):
                try:
                    user.profile.bio = form.cleaned_data.get('bio', '')
                    user.profile.phone = form.cleaned_data.get('phone', '')
                    user.profile.save()
                except Profile.DoesNotExist:
                     pass 
            
            messages.success(request, 'Your account has been created! You can now log in')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'core/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have successfully logged out.')
    return redirect('home')

@login_required
def dashboard(request):
    total_interviews = Interview.objects.count()
    user_results = InterviewResult.objects.filter(user=request.user)
    completed_interviews = user_results.filter(status='completed').count()
    in_progress_interviews = user_results.filter(status='in_progress').count()
    
    avg_score_agg = user_results.filter(status='completed').aggregate(Avg('score'))
    average_score = avg_score_agg['score__avg'] or 0.0

    all_interviews = Interview.objects.all().order_by('-created_at')[:5]
    recent_interviews_data = []
    
    for interview in all_interviews:
        result = user_results.filter(interview=interview).first()
        status = result.status if result else 'not_started'
        score = result.score if result else 0
        
        recent_interviews_data.append({
            'pk': interview.pk,
            'title': interview.title,
            'created_at': interview.created_at,
            'get_category_display': interview.get_category_display(),
            'status': status,
            'score': score
        })

    total_questions_answered = completed_interviews * 5 
    
    total_time_spent = 0
    for res in user_results.filter(status='completed'):
        total_time_spent += res.interview.duration

    best_score = 0
    if completed_interviews > 0:
        best_agg = user_results.filter(status='completed').order_by('-score').first()
        if best_agg:
            best_score = best_agg.score

    context = {
        'total_interviews': total_interviews,
        'completed_interviews': completed_interviews,
        'in_progress_interviews': in_progress_interviews,
        'average_score': average_score,
        'recent_interviews': recent_interviews_data,
        'total_questions_answered': total_questions_answered,
        'total_time_spent': total_time_spent,
        'best_score': best_score
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def profile(request):
    return render(request, 'core/profile.html')

@login_required
def edit_profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        if not hasattr(request.user, 'profile'):
            Profile.objects.create(user=request.user)
        p_form = ProfileUpdateForm(request.POST, instance=request.user.profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your account has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        if not hasattr(request.user, 'profile'):
            Profile.objects.create(user=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'core/edit_profile.html', context)

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'core/change_password.html', {'form': form})

@login_required
def interview_list(request):
    interviews = Interview.objects.all().order_by('-created_at')
    
    category = request.GET.get('category')
    difficulty = request.GET.get('difficulty')
    status = request.GET.get('status')
    
    if category:
        interviews = interviews.filter(category=category)
    if difficulty:
        interviews = interviews.filter(difficulty=difficulty)
        
    user_results = InterviewResult.objects.filter(user=request.user)
    result_map = {res.interview_id: res for res in user_results}
    
    annotated_interviews = []
    for interview in interviews:
        result = result_map.get(interview.id)
        i_status = result.status if result else 'not_started'
        i_score = result.score if result else 0
        
        if status and i_status != status:
            continue
            
        interview.status = i_status
        interview.score = i_score
        annotated_interviews.append(interview)
        
    return render(request, 'core/interview_list.html', {'interviews': annotated_interviews})

@login_required
def interview_detail(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    return render(request, 'core/interview_detail.html', {'interview': interview})

@login_required
def create_interview(request):
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.created_by = request.user
            interview.save()
            form.save_m2m()
            messages.success(request, 'Interview created successfully!')
            return redirect('interview_list')
    else:
        form = InterviewForm()
    return render(request, 'core/interview_form.html', {'form': form})

@login_required
def edit_interview(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    if request.method == 'POST':
        form = InterviewForm(request.POST, instance=interview)
        if form.is_valid():
            form.save()
            messages.success(request, 'Interview updated successfully!')
            return redirect('interview_list')
    else:
        form = InterviewForm(instance=interview)
    return render(request, 'core/interview_form.html', {'form': form})

@login_required
def delete_interview(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    interview.delete()
    messages.success(request, 'Interview deleted.')
    return redirect('interview_list')

@login_required
def start_interview(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    result, created = InterviewResult.objects.get_or_create(
        user=request.user, 
        interview=interview,
    )
    if result.status == 'not_started':
        result.status = 'in_progress'
        result.save()
        
    questions = interview.questions.all()
    questions_data = []
    for q in questions:
        q_item = {
            'id': q.id,
            'text': q.text,
            'category': q.get_category_display(),
            'difficulty': q.get_difficulty_display(),
            'question_type': q.question_type,
            'options': []
        }
        if q.question_type == 'mcq':
            for opt in q.options.all():
                q_item['options'].append({
                    'id': opt.id,
                    'text': opt.text
                })
        questions_data.append(q_item)
        
    context = {
        'interview': interview,
        'questions': questions,
        'questions_json': json.dumps(questions_data)
    }
    return render(request, 'core/interview_start.html', context)

@login_required
def submit_interview(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    result = get_object_or_404(InterviewResult, user=request.user, interview=interview)
    result.status = 'completed'
    result.completed_at = timezone.now()
    
    total_q = interview.questions.count()
    answered_q = len(result.answers)
    result.score = (answered_q / total_q * 100) if total_q > 0 else 0
    
    result.save()
    return redirect('interview_result', pk=pk)

@login_required
def interview_result(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    result = get_object_or_404(InterviewResult, user=request.user, interview=interview)
    return render(request, 'core/interview_result.html', {'interview': interview, 'result': result})

@login_required
def submit_answer(request, pk):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            answers = data.get('answers', {})
            interview = get_object_or_404(Interview, pk=pk)
            result = get_object_or_404(InterviewResult, user=request.user, interview=interview)
            result.answers.update(answers)
            result.save()
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Invalid request method'})

def get_interview_questions(request, pk):
    return render(request, 'core/home.html')

def complete_interview(request, pk):
    return render(request, 'core/home.html')

def contact(request):
    if request.method == 'POST':
        messages.success(request, "Your message has been sent successfully!")
        return redirect('contact')
    return render(request, 'core/contact.html')

def subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        messages.success(request, f"Thank you for subscribing! We'll send updates to {email}.")
        return redirect(request.META.get('HTTP_REFERER', 'home'))
    return redirect('home')