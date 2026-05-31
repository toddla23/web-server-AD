from django import forms
from pybo.models import Question, Answer, Comment, Report


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["subject", "content"]
        labels = {
            "subject": "제목",
            "content": "내용",
        }


class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ["content"]
        labels = {
            "content": "답변내용",
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        labels = {
            "content": "댓글내용",
        }


class ReportForm(forms.ModelForm):

    class Meta:
        model = Report

        fields = ["reason"]

        labels = {"reason": "신고 사유"}
