from rest_framework import serializers
from .models import Keyword, ContentItem, Flag

class KeywordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Keyword
        fields = ['id', 'name']

class FlagSerializer(serializers.ModelSerializer):
    # These extra fields pull the actual text of the keyword and title
    # so our API output is easy for humans to read!
    keyword_name = serializers.CharField(source='keyword.name', read_only=True)
    content_title = serializers.CharField(source='content_item.title', read_only=True)

    class Meta:
        model = Flag
        fields = ['id', 'keyword_name', 'content_title', 'score', 'status']