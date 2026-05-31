from django.utils import timezone
from pybo.models import Question


class QuestionService:

    @staticmethod
    def create_question(user, form) -> Question:
        question = form.save(commit=False)
        question.author = user
        question.create_date = timezone.now()
        question.save()

        return question

    @staticmethod
    def modify_question(user, form, question: Question) -> Question:
        if user != question.author:
            raise PermissionError("수정 권한이 없습니다.")

        question = form.save(commit=False)
        question.author = user
        question.modify_date = timezone.now()
        question.save()

        return question

    @staticmethod
    def delete_question(user, question: Question) -> None:
        if user != question.author:
            raise PermissionError("삭제 권한이 없습니다.")

        question.delete()

    @staticmethod
    def increase_view_count(question: Question) -> None:
        question.view_count += 1
        question.save()

    @staticmethod
    def get_top_questions(limit: int = 5):
        return Question.get_popular_questions()[:limit]
