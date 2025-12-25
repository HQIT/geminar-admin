from django.urls import path
from .callback_views import (
    AvatarMotionCallbackView, OrderCallbackView,
    SeminarCallbackView, SpeakerCallbackView
)

urlpatterns = [
    # Worker 回调 API
    path('callback/avatar/<uuid:pk>/motions/', AvatarMotionCallbackView.as_view(), name='callback-avatar-motions'),
    path('callback/order/<uuid:pk>/', OrderCallbackView.as_view(), name='callback-order'),
    path('callback/seminar/<uuid:pk>/', SeminarCallbackView.as_view(), name='callback-seminar'),
    path('callback/speaker/<uuid:pk>/', SpeakerCallbackView.as_view(), name='callback-speaker'),
]

