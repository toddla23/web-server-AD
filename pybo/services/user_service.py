from pybo.models import Question, Answer


class UserService:

    @staticmethod
    def get_statistics(user) -> dict:

        return {
            "question_count":
                Question.objects.filter(
                    author=user
                ).count(),

            "answer_count":
                Answer.objects.filter(
                    author=user
                ).count(),

            "bookmark_count":
                Question.objects.filter(
                    bookmarker=user
                ).count(),

            "received_vote_count":
                sum(
                    q.voter.count()
                    for q in Question.objects.filter(author=user)
                )
        }