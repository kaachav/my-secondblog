from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Chapter, Note
import json

def index(request):
    chapters = Chapter.objects.all()
    return render(request, 'index.html', {'chapters': chapters})

def notes_list(request, chapter_id):
    chapter = get_object_or_404(Chapter, id=chapter_id)
    if request.method == "GET":
        notes = list(chapter.notes.values())
        return JsonResponse(notes, safe=False)
    elif request.method == "POST":
        data = json.loads(request.body)
        note = Note.objects.create(
            chapter=chapter,
            title=data['title'],
            content=data['content']
        )
        return JsonResponse({'id': note.id, 'title': note.title, 'content': note.content})

def note_update(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    data = json.loads(request.body)
    note.title = data['title']
    note.content = data['content']
    note.save()
    return JsonResponse({'id': note.id, 'title': note.title, 'content': note.content})

def note_delete(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    note.delete()
    return JsonResponse({'status': 'deleted'})
