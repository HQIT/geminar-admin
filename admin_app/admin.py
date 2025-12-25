from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html

from core.models import Seminar, GenerationOrder, Voice, Speaker, Avatar
from core.serializers import AvatarSerializer, SpeakerSerializer
from celery import current_app

admin.site.site_header = admin.site.site_title = admin.site.index_title = _("Geminar Admin")


def send_task_to_worker(task_name, *args, **kwargs):
    current_app.send_task(task_name, args=args, kwargs=kwargs)


class AvatarAdmin(admin.ModelAdmin):
    list_display = ('name', 'portrait_preview', 'description', 'type', 'motions', 'id')

    def portrait_preview(self, obj):
        if obj.portrait:
            return format_html('<img src="{}" width="24" height="24" />', obj.portrait.url)
        return ""
    portrait_preview.short_description = 'Preview'

    actions = ['create_def_motions_clips']

    def create_def_motions_clips(self, request, queryset):
        for avatar in queryset:
            serializer = AvatarSerializer(avatar)
            data = dict(serializer.data)
            data['id'] = str(data['id'])
            send_task_to_worker('worker.tasks.handle_avatar_created', data)
    create_def_motions_clips.short_description = _("Generate Motions Videos")


class SpeakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'avatar_info', 'covers', 'voice_info', 'owner', 'type', 'description', 'id')

    def avatar_info(self, obj):
        if obj.avatar:
            return format_html('<img src="{}" width="24" height="24" />', obj.avatar.portrait.url)
        return ""
    avatar_info.short_description = 'Avatar'

    def voice_info(self, obj):
        if obj.voice:
            return f"{obj.voice.title}"
        return ""
    voice_info.short_description = 'Voice'

    actions = ['generate_speaker_covers']

    def generate_speaker_covers(self, request, queryset):
        for speaker in queryset:
            data = {
                'id': str(speaker.id),
                'avatar': {
                    'portrait_path': speaker.avatar.portrait.path if speaker.avatar else None
                }
            }
            send_task_to_worker('worker.tasks.handle_speaker_created', data)
    generate_speaker_covers.short_description = _("Generate Speaker Covers")


class VoiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'sample_preview', 'description', 'id')

    def sample_preview(self, obj):
        if obj.sample:
            return format_html('<audio src="{}" />', obj.sample.url)
        return ""
    sample_preview.short_description = 'Sample'


class SeminarAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'owner', 'state', 'speaker', 'cover_preview', 'status', 'resources', 'id')

    def cover_preview(self, obj):
        if obj.cover:
            return format_html('<img style="border: 1px solid #CCC" src="{}" height="24" />', obj.cover)
        return ""
    cover_preview.short_description = 'Cover'


class GenerationOrderAdmin(admin.ModelAdmin):
    list_display = ('seminar', 'state', 'created_at', 'id')

    def delete_model(self, request, obj):
        print(f"TODO: check order state, cancel if needed, then delete {obj}")
        super().delete_model(request, obj)


admin.site.register(Speaker, SpeakerAdmin)
admin.site.register(Avatar, AvatarAdmin)
admin.site.register(Voice, VoiceAdmin)
admin.site.register(Seminar, SeminarAdmin)
admin.site.register(GenerationOrder, GenerationOrderAdmin)

