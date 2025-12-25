# Geminar Admin

微课平台管理后台

## 功能

- Django Admin 管理界面
- 数据模型管理（Avatar、Speaker、Voice、Seminar、GenerationOrder）
- Worker 回调 API
- 数据库 migrations 管理

## 架构

```
┌─────────────────────────────────────┐
│  geminar-admin (本仓库)              │
│  ├── Django Admin (/admin/)         │
│  ├── 数据模型 (core/models.py)       │
│  ├── Worker 回调 API                 │
│  └── 数据库管理                      │
└─────────────────────────────────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
┌─────────┐  ┌─────────────┐
│ console │  │   worker    │
│ 用户门户 │  │  执行引擎   │
└─────────┘  └─────────────┘
```

## 快速开始

1. 配置环境变量
```bash
cp .env.example .env
```

2. 初始化数据库
```bash
python manage.py migrate
python manage.py createsuperuser
```

3. 启动服务
```bash
# 开发环境
python manage.py runserver 0.0.0.0:8000

# 生产环境
docker compose up -d
```

## API 端点

| 路径 | 说明 |
|------|------|
| /admin/ | Django 管理后台 |
| /api/callback/avatar/<id>/motions/ | Avatar motions 回调 |
| /api/callback/order/<id>/ | Order 状态回调 |
| /api/callback/seminar/<id>/ | Seminar 状态回调 |
| /api/callback/speaker/<id>/ | Speaker 状态回调 |

