from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Question, Option, UserProfile, Interview, InterviewQuestion, UserAnswer

class Command(BaseCommand):
    help = 'Create sample data for the Interview Prep App'

    def handle(self, *args, **kwargs):
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))

        # Create sample user
        if not User.objects.filter(username='user1').exists():
            user = User.objects.create_user(
                username='user1',
                email='user1@example.com',
                password='user123',
                first_name='John',
                last_name='Doe'
            )
            UserProfile.objects.get_or_create(user=user)
            self.stdout.write(self.style.SUCCESS('Sample user created: user1 / user123'))

        # Create sample questions
        questions_data = [
            {
                'question_text': 'What is the time complexity of binary search?',
                'question_type': 'mcq',
                'category': 'technical',
                'difficulty': 'medium',
                'explanation': 'Binary search has a time complexity of O(log n) because it halves the search space in each step.',
                'hint': 'Think about how many times you can divide n by 2'
            },
            {
                'question_text': 'Explain the difference between TCP and UDP.',
                'question_type': 'text',
                'category': 'technical',
                'difficulty': 'medium',
                'hint': 'Consider reliability and speed'
            },
            {
                'question_text': 'Tell me about yourself.',
                'question_type': 'text',
                'category': 'hr',
                'difficulty': 'easy',
                'hint': 'Focus on professional background and relevant experience'
            },
            {
                'question_text': 'What is a primary key in a database?',
                'question_type': 'mcq',
                'category': 'technical',
                'difficulty': 'easy',
                'explanation': 'A primary key is a unique identifier for each record in a table.',
                'hint': 'Think about uniqueness and identification'
            },
            {
                'question_text': 'Describe a challenging project you worked on.',
                'question_type': 'text',
                'category': 'behavioral',
                'difficulty': 'medium',
                'hint': 'Use the STAR method: Situation, Task, Action, Result'
            }
        ]

        for data in questions_data:
            question, created = Question.objects.get_or_create(
                question_text=data['question_text'],
                defaults={
                    'question_type': data['question_type'],
                    'category': data['category'],
                    'difficulty': data['difficulty'],
                    'explanation': data.get('explanation', ''),
                    'hint': data.get('hint', '')
                }
            )
            
            if created and data['question_type'] == 'mcq':
                # Add options for MCQ
                if 'binary search' in data['question_text']:
                    Option.objects.create(question=question, text='O(n)', is_correct=False)
                    Option.objects.create(question=question, text='O(log n)', is_correct=True)
                    Option.objects.create(question=question, text='O(n log n)', is_correct=False)
                    Option.objects.create(question=question, text='O(1)', is_correct=False)
                elif 'primary key' in data['question_text']:
                    Option.objects.create(question=question, text='A unique identifier for each record', is_correct=True)
                    Option.objects.create(question=question, text='A foreign key reference', is_correct=False)
                    Option.objects.create(question=question, text='An index on multiple columns', is_correct=False)
                    Option.objects.create(question=question, text='A default value for a column', is_correct=False)

        self.stdout.write(self.style.SUCCESS('Sample questions created'))

        self.stdout.write(self.style.SUCCESS('Sample data creation completed!'))