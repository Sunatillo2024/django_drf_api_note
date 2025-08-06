from rest_framework import generics
from .models import Note
from .serialiers import  UpdateNoteSerializer, CreateNoteSerializer


class NoteList(generics.ListCreateAPIView):
    queryset = Note.objects.all()
    serializer_class = CreateNoteSerializer


class NoteDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Note.objects.all()
    serializer_class = UpdateNoteSerializer


