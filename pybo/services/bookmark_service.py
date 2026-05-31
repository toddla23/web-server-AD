from pybo.models import Question


class BookmarkService:

    @staticmethod
    def toggle_bookmark(user, question: Question) -> bool:

        if question.bookmarker.filter(id=user.id).exists():
            question.bookmarker.remove(user)
            return False

        question.bookmarker.add(user)
        return True