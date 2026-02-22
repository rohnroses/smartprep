from rest_framework import serializers
from .models import Subject, Topic, Question, Answer, TestAttempt, UserAnswer

class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'text']

class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)
    topic_name = serializers.CharField(source='topic.title', read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'topic_name', 'text', 'image', 'audio', 'answers']

class TestAttemptSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class DetailUserAnswerSerializer(serializers.ModelSerializer):
        question_text = serializers.CharField(source='question.text', read_only=True)
        is_correct = serializers.BooleanField(source='selected_answer.is_correct', read_only=True)
        
        class Meta:
            model = UserAnswer
            fields = ['question_text', 'is_correct']

    user_answers = DetailUserAnswerSerializer(many=True, read_only=True)

    class Meta:
        model = TestAttempt
        fields = ['id', 'subject_name', 'score', 'start_time', 'is_finished', 'user_answers']

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class StartTestSerializer(serializers.Serializer):
    subject_id = serializers.IntegerField()
    count = serializers.IntegerField(default=20)

class AnswerSubmitSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    selected_answer_id = serializers.IntegerField()

class SubmitTestSerializer(serializers.Serializer):
    attempt_id = serializers.IntegerField()
    answers = AnswerSubmitSerializer(many=True)