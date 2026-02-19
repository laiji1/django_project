from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    text = request.GET.get('text', 'Default Text')
    TextRecord.objects.create(content=text)
    return HttpResponse("Record added successfully!")

def show_records(request):
    records = TextRecord.objects.all()
    output = ""

    for record in records:
        output += record.content + "<br>"

    return HttpResponse(output)
