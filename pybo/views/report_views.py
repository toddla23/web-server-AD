from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect

from django.contrib import messages
from django.contrib.auth.decorators import login_required

from pybo.models import Question
from pybo.forms import ReportForm

from pybo.services.report_service import ReportService


@login_required(login_url="common:login")
def report_question(request, question_id):

    question = get_object_or_404(Question, pk=question_id)

    if request.method == "POST":

        form = ReportForm(request.POST)

        if form.is_valid():

            try:

                ReportService.create_report(
                    request.user, question, form.cleaned_data["reason"]
                )

                messages.success(request, "신고가 접수되었습니다.")

                return redirect("pybo:detail", question_id=question.id)

            except ValueError as e:

                messages.error(request, str(e))

    else:

        form = ReportForm()

    context = {"form": form, "question": question}

    return render(request, "pybo/report_form.html", context)
