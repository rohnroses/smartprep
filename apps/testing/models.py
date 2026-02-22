from django.db import models
from django.core.validators import MinValueValidator
from django.conf import settings

class Subject(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    exam_time = models.IntegerField(default=60, validators=[MinValueValidator(1)]) # в минутах

    def __str__(self):
        return self.name

class Topic(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.subject.name} | {self.title}"

class Question(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    image = models.ImageField(upload_to='questions/images/', null=True, blank=True)
    audio = models.FileField(upload_to='questions/audio/', null=True, blank=True)
    ai_explanation = models.TextField(blank=True)

    def __str__(self):
        return f"{self.topic.title} | {self.text[:50]}..."

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text[:30]} ({'✅' if self.is_correct else '❌'})"

class TestAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attempts')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    is_finished = models.BooleanField(default=False)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(default=0)

class UserAnswer(models.Model):
    test_attempt = models.ForeignKey(TestAttempt, on_delete=models.CASCADE, related_name='user_answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_answer = models.ForeignKey(Answer, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Ответ на {self.question.id}"