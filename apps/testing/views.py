import random
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Subject, Question, TestAttempt, Answer, UserAnswer
from .serializers import QuestionSerializer, TestAttemptSerializer, StartTestSerializer
from drf_spectacular.utils import extend_schema
from django.utils import timezone
from .serializers import SubmitTestSerializer, QuestionSerializer
from django.utils import timezone

class TestViewSet(viewsets.GenericViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = QuestionSerializer

    @extend_schema(request=StartTestSerializer)
    @action(detail=False, methods=['post'])
    def start_test(self, request):
        subject_id = request.data.get('subject_id')
        q_count = int(request.data.get('count', 20)) 
        
        try:
            subject = Subject.objects.get(id=subject_id)
        except Subject.DoesNotExist:
            return Response({"error": "Subject not found"}, status=status.HTTP_404_NOT_FOUND)

        user = request.user
        if user.allowed_attempts <= 0:
            return Response({"error": "No attempts left"}, status=status.HTTP_403_FORBIDDEN)


        attempt = TestAttempt.objects.create(user=user, subject=subject)
        
        user.allowed_attempts -= 1
        user.save()

        all_questions = list(Question.objects.filter(topic__subject=subject))
        
        if len(all_questions) < q_count:
            q_count = len(all_questions) # Если в базе меньше вопросов, чем просят
            
        random_questions = random.sample(all_questions, q_count)
        
        serializer = QuestionSerializer(random_questions, many=True)
        return Response({
            "attempt_id": attempt.id,
            "questions": serializer.data
        })
    

    @extend_schema(request=SubmitTestSerializer)
    @action(detail=False, methods=['post'])
    def submit_test(self, request):
        serializer = SubmitTestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        attempt_id = serializer.validated_data['attempt_id']
        user_answers_data = serializer.validated_data['answers']
        
        try:
            attempt = TestAttempt.objects.get(id=attempt_id, user=request.user)
        except TestAttempt.DoesNotExist:
            return Response({"error": "Attempt not found"}, status=404)
            
        if attempt.is_finished:
            return Response({"error": "This attempt is already finished"}, status=400)

        score = 0
        user_answer_objects = []

        for item in user_answers_data:
            question_id = item['question_id']
            answer_id = item['selected_answer_id']
            
            is_correct = Answer.objects.filter(id=answer_id, question_id=question_id, is_correct=True).exists()
            if is_correct:
                score += 1
            
            user_answer_objects.append(UserAnswer(
                test_attempt=attempt,
                question_id=question_id,
                selected_answer_id=answer_id
            ))

        UserAnswer.objects.bulk_create(user_answer_objects)

        attempt.score = score
        attempt.is_finished = True
        attempt.end_time = timezone.now()
        attempt.save()

        return Response({
            "score": score,
            "total_questions": len(user_answers_data),
            "percentage": (score / len(user_answers_data) * 100) if user_answers_data else 0
        })
    
    @extend_schema(responses=TestAttemptSerializer(many=True))
    @action(detail=False, methods=['get'])
    def history(self, request):
        """Возвращает историю тестов текущего пользователя"""
        attempts = TestAttempt.objects.filter(user=request.user, is_finished=True).order_by('-start_time')
        serializer = TestAttemptSerializer(attempts, many=True)
        return Response(serializer.data)