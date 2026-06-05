from django.urls import path
from .views import StartSession, SubmitAnswer, GetResult

urlpatterns = [
    path('session/start/', StartSession.as_view()),
    path('session/answer/<int:question_id>/', SubmitAnswer.as_view()),
    path('session/result/<int:session_id>/', GetResult.as_view()),
]