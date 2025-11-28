from django.views.generic import ListView

from .models import Article


class ArticlesListView(ListView):
    """
    Представление для вывода списка статей блога.

    Использует оптимизированный QuerySet с подгрузкой связанных сущностей
    (автор, категория, теги) и исключением неиспользуемого поля `content`.
    """

    model = Article
    template_name = "blogapp/article_list.html"
    context_object_name = "articles"

    def get_queryset(self):
        """
        Возвращает оптимизированный QuerySet статей.

        Для предотвращения проблемы N+1 запроса:
        * select_related используется для ForeignKey-связей (author, category);
        * prefetch_related используется для ManyToMany-связи (tags);
        * defer исключает поле `content`, которое не используется в шаблоне.
        """
        queryset = (
            Article.objects
            .select_related("author", "category")
            .prefetch_related("tags")
            .defer("content")
        )
        return queryset
