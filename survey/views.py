from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Survey, Question, Choice, Response


# Display all surveys
@login_required
def survey_list(request):
    surveys = Survey.objects.all()
    return render(request, 'survey.html', {'surveys': surveys})


# Take Survey
@login_required
def take_survey(request, survey_id):
    survey = get_object_or_404(Survey, id=survey_id)
    questions = survey.question_set.all()

    if request.method == 'POST':

        for question in questions:
            choice_id = request.POST.get(str(question.id))

            if choice_id:
                choice = Choice.objects.get(id=choice_id)

                Response.objects.create(
                    user=request.user,
                    question=question,
                    choice=choice
                )

        # Redirect to Thank You page
        return redirect('thank_you')

    return render(request, 'take_survey.html', {
        'survey': survey,
        'questions': questions
    })


# Results Page
@login_required
def survey_results(request, survey_id):
    survey = get_object_or_404(Survey, id=survey_id)
    questions = survey.question_set.all()

    return render(request, 'results.html', {
        'survey': survey,
        'questions': questions
    })


# Thank You Page
@login_required
def thank_you(request):
    return render(request, 'thank_you.html')