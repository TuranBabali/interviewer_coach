from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import InterviewSession, Question, Answer
from .serializers import SessionSerializer
from .gemini_service import generate_questions, evaluate_answer


class StartSession(APIView):
    def post(self, request):
        job_role = request.data.get('job_role')
        if not job_role:
            return Response({'error': 'job_role is required'}, status=status.HTTP_400_BAD_REQUEST)

        session = InterviewSession.objects.create(job_role=job_role)
        questions = generate_questions(job_role)

        for i, q in enumerate(questions):
            Question.objects.create(session=session, text=q, order=i + 1)

        serializer = SessionSerializer(session)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SubmitAnswer(APIView):
    def post(self, request, question_id):
        try:
            question = Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            return Response({'error': 'Question not found'}, status=status.HTTP_404_NOT_FOUND)

        answer_text = request.data.get('answer')
        if not answer_text:
            return Response({'error': 'answer is required'}, status=status.HTTP_400_BAD_REQUEST)

        result = evaluate_answer(question.text, answer_text)

        Answer.objects.update_or_create(
            question=question,
            defaults={
                'text': answer_text,
                'score': result['score'],
                'feedback': result['feedback'],
                'ideal_answer': result['ideal_answer'],
            }
        )

        # update session score
        session = question.session
        answers = Answer.objects.filter(question__session=session)
        scores = [a.score for a in answers if a.score is not None]
        if scores:
            session.overall_score = round(sum(scores) / len(scores), 1)
            session.save()

        return Response(result, status=status.HTTP_200_OK)


class GetResult(APIView):
    def get(self, request, session_id):
        try:
            session = InterviewSession.objects.get(id=session_id)
        except InterviewSession.DoesNotExist:
            return Response({'error': 'Session not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = SessionSerializer(session)
        return Response(serializer.data)