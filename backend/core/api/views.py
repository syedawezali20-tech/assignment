from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Conversation
from agents.graphs import graph
@api_view(["POST"])
def ask_question(request):
    question = request.data.get("question")

    result = graph.invoke({"question": question})

    answer = result["answer"]

    Conversation.objects.create(
        question=question,
        answer=answer
    )

    return Response({
        "plan": result.get("plan"),
        "result": result.get("result"),
        "answer": answer
    })