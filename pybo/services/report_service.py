from django.utils import timezone

from pybo.models import Report, Question


class ReportService:

    @staticmethod
    def create_report(
        user,
        question: Question,
        reason: str
    ) -> Report:

        if question.author == user:
            raise ValueError(
                '본인 글은 신고할 수 없습니다.'
            )

        if Report.objects.filter(
            reporter=user,
            question=question
        ).exists():

            raise ValueError(
                '이미 신고한 게시글입니다.'
            )

        report = Report.objects.create(
            reporter=user,
            question=question,
            reason=reason,
            create_date=timezone.now()
        )

        return report