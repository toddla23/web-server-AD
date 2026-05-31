from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from pybo.services.question_service import QuestionService
from ..models import Question
from django.contrib.auth.decorators import login_required
from pybo.services.user_service import UserService
from django.db.models import Q

def index(request):
    """
    pybo 목록 출력
    """

    page = request.GET.get("page", "1")
    kw = request.GET.get("kw", "")

    question_list = Question.objects.order_by("-create_date")

    if kw:
        question_list = question_list.filter(
            Q(subject__icontains=kw)
            | Q(content__icontains=kw)
            | Q(author__username__icontains=kw)
        ).distinct()

    paginator = Paginator(question_list, 10)
    page_obj = paginator.get_page(page)

    popular_questions = QuestionService.get_top_questions()

    context = {
        "question_list": page_obj,
        "popular_questions": popular_questions,
        "kw": kw,
    }

    return render(request, "pybo/question_list.html", context)


def detail(request, question_id):

    question = get_object_or_404(Question, pk=question_id)

    view_key = f"viewed_question_{question.id}"

    if not request.session.get(view_key):
        QuestionService.increase_view_count(question)
        request.session[view_key] = True

    context = {"question": question}

    return render(request, "pybo/question_detail.html", context)


@login_required(login_url="common:login")
def mypage(request):

    statistics = UserService.get_statistics(request.user)

    context = {"statistics": statistics}

    return render(request, "pybo/mypage.html", context)
