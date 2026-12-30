from django.shortcuts import render


def index(request):
    context = {
        "title": "Заметки о Python",
        "description": "В этом блоге я разбираю задачи из курса Python 622 на коротких примерах.",
        "author": {"name": "Владимир", "role": "студент Академии TOP"},
        "topic": "Как Django находит нужную страницу",
        "text": (
            "Когда я открываю /about/, Django ищет путь about/ в config/urls.py "
            "и вызывает функцию about. Она передаёт данные автора в шаблон, "
            "а браузер получает готовую страницу."
        ),
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "title": "О проекте",
        "project": "Заметки о Python",
        "author": "Владимир",
        "tools": {
            "framework": "Django",
            "templates": "Django Template Language",
            "settings": "django-environ",
        },
    }
    return render(request, "blog/about.html", context)
