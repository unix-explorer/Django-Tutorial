from django.shortcuts import render, get_object_or_404
from .models import Question, Choice

# Create your views here.
def index(request):
    latest_question_list = Question.objects.order_by("pub_date")[:5]

    context = dict(latest_question_list=latest_question_list)
    
    return render(request, 'polls/index.html',context)

def detail(request, question_id: int):
    question = get_object_or_404(Question, id=question_id)
    return render(request, 'polls/detail.html', dict(question=question))

def results(request, question_id: int):
    response = f"Youre are looking at results of question {question_id}"
    return HttpResponse(response)

def vote(request, question_id: int):
    return HttpResponse(f"You're voting on question {question_id}")
