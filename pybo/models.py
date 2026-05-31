from django.contrib.auth.models import User
from django.db import models
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta


class Question(models.Model):
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="author_question"
    )
    subject = models.CharField(max_length=200)
    content = models.TextField()
    create_date = models.DateTimeField()
    modify_date = models.DateTimeField(null=True, blank=True)
    voter = models.ManyToManyField(User, related_name="voter_question")
    view_count = models.PositiveIntegerField(default=0)
    bookmarker = models.ManyToManyField(User, related_name="bookmark_question")

    def __str__(self):
        return self.subject @ classmethod

    @classmethod
    def get_popular_questions(cls):
        yesterday = timezone.now() - timedelta(days=1)

        return (
            cls.objects
            .filter(create_date__gte=yesterday)
            .annotate(vote_count=Count('voter'))
            .order_by('-view_count', '-vote_count')
        )

    @classmethod
    def get_bookmarked_questions(cls, user):
        return cls.objects.filter(bookmarker=user)


class Answer(models.Model):
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="author_answer"
    )
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    content = models.TextField()
    create_date = models.DateTimeField()
    modify_date = models.DateTimeField(null=True, blank=True)
    voter = models.ManyToManyField(User, related_name="voter_answer")


class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    create_date = models.DateTimeField()
    modify_date = models.DateTimeField(null=True, blank=True)
    question = models.ForeignKey(
        Question, null=True, blank=True, on_delete=models.CASCADE
    )
    answer = models.ForeignKey(Answer, null=True, blank=True, on_delete=models.CASCADE)


class Report(models.Model):
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    reason = models.TextField()

    create_date = models.DateTimeField()
