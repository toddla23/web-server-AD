from django.utils import timezone
from pybo.models import Answer, Question


class AnswerService:

    @staticmethod
    def create_answer(user, form, question: Question) -> Answer:
        answer = form.save(commit=False)
        answer.author = user
        answer.create_date = timezone.now()
        answer.question = question
        answer.save()

        return answer

    @staticmethod
    def modify_answer(user, form, answer: Answer) -> Answer:
        if user != answer.author:
            raise PermissionError("수정 권한이 없습니다.")

        answer = form.save(commit=False)
        answer.author = user
        answer.modify_date = timezone.now()
        answer.save()

        return answer

    @staticmethod
    def delete_answer(user, answer: Answer) -> None:
        if user != answer.author:
            raise PermissionError("삭제 권한이 없습니다.")

        answer.delete()