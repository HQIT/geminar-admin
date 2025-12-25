from rest_framework import serializers
from .models import Seminar, GenerationOrder, Voice, Avatar, Speaker, AvatarAction


class SeminarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seminar
        fields = '__all__'


class GenerationOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenerationOrder
        fields = '__all__'


class GenerationOrderWorkerSerializer(serializers.ModelSerializer):
    """用于发送给 Worker 的序列化器，包含完整关联数据"""
    seminar_id = serializers.UUIDField(source='seminar.id')
    seminar_title = serializers.CharField(source='seminar.title')
    slides = serializers.SerializerMethodField()
    speaker = serializers.SerializerMethodField()

    class Meta:
        model = GenerationOrder
        fields = ['id', 'state', 'seminar_id', 'seminar_title', 'slides', 'speaker']

    def get_slides(self, obj):
        return obj.seminar.resources.get('slides', [])

    def get_speaker(self, obj):
        speaker = obj.seminar.speaker
        if not speaker:
            return None
        return {
            'id': str(speaker.id),
            'voice_code': speaker.voice.code if speaker.voice else 'default',
            'avatar': {
                'id': str(speaker.avatar.id) if speaker.avatar else None,
                'portrait': speaker.avatar.portrait.url if speaker.avatar else None,
                'motions': speaker.avatar.motions if speaker.avatar else {}
            }
        }


class VoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voice
        fields = '__all__'


class AvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avatar
        fields = '__all__'


class AvatarActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvatarAction
        fields = '__all__'


class AvatarDetailSerializer(serializers.ModelSerializer):
    actions = AvatarActionSerializer(many=True, read_only=True)

    class Meta:
        model = Avatar
        fields = '__all__'


class SpeakerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Speaker
        fields = '__all__'

