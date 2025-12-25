"""
Worker 回调 API
用于 geminar-worker 更新任务状态
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from core.models import Avatar, GenerationOrder, Seminar, Speaker
import logging

_logger = logging.getLogger(__name__)


class AvatarMotionCallbackView(APIView):
    """更新 Avatar motions"""
    authentication_classes = []
    permission_classes = []

    def patch(self, request, pk):
        avatar = get_object_or_404(Avatar, pk=pk)
        motions = request.data.get('motions', {})
        
        if motions:
            avatar.motions.update(motions)
            avatar.save()
            _logger.info(f"Avatar {pk} motions updated: {motions}")
        
        return Response({'status': 'ok', 'motions': avatar.motions})


class OrderCallbackView(APIView):
    """更新 GenerationOrder 状态"""
    authentication_classes = []
    permission_classes = []

    def patch(self, request, pk):
        order = get_object_or_404(GenerationOrder, pk=pk)
        
        if state := request.data.get('state'):
            order.state = state
        if status_data := request.data.get('status'):
            order.status.update(status_data)
        
        order.save()
        _logger.info(f"Order {pk} updated: state={order.state}")
        
        return Response({'status': 'ok', 'state': order.state})


class SeminarCallbackView(APIView):
    """更新 Seminar 状态"""
    authentication_classes = []
    permission_classes = []

    def patch(self, request, pk):
        seminar = get_object_or_404(Seminar, pk=pk)
        
        if state := request.data.get('state'):
            seminar.state = state
        if status_data := request.data.get('status'):
            seminar.status.update(status_data)
        if resources := request.data.get('resources'):
            seminar.resources.update(resources)
        
        seminar.save()
        _logger.info(f"Seminar {pk} updated: state={seminar.state}, progress={seminar.status.get('progress')}")
        
        return Response({
            'status': 'ok', 
            'state': seminar.state,
            'progress': seminar.status.get('progress')
        })


class SpeakerCallbackView(APIView):
    """更新 Speaker 状态"""
    authentication_classes = []
    permission_classes = []

    def patch(self, request, pk):
        speaker = get_object_or_404(Speaker, pk=pk)
        
        if covers := request.data.get('covers'):
            speaker.covers.update(covers)
        if motions := request.data.get('motions'):
            speaker.motions.update(motions)
        
        speaker.save()
        _logger.info(f"Speaker {pk} updated")
        
        return Response({'status': 'ok'})

