from rest_framework import serializers
from django.utils.html import escape
from .models import Note


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ('id', 'title', 'content', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

    def validate_title(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Title is required')
        return escape(value)

    def validate_content(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Content is required')
        return value  # Typically don't escape content as it may contain formatted text


class CreateNoteSerializer(NoteSerializer):
    # Explicitly declare required fields for creation
    title = serializers.CharField(required=True, max_length=200)
    content = serializers.CharField(required=True)


class UpdateNoteSerializer(NoteSerializer):
    # Make fields optional for updates
    title = serializers.CharField(required=False, max_length=200)
    content = serializers.CharField(required=False)
