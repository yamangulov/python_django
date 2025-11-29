from django.db import models


class Author(models.Model):
    """
    Модель автора статьи в блоге.

    Хранит основную информацию об авторе:
    - name: имя автора;
    - bio: краткая биография автора.
    """

    name = models.CharField(
        max_length=100,
        verbose_name="Имя автора",
        help_text="Имя или псевдоним автора статьи.",
    )
    bio = models.TextField(
        verbose_name="Биография автора",
        help_text="Краткая биография автора, произвольный текст.",
        blank=True,
    )

    def __str__(self) -> str:
        """
        Возвращает человеко-читаемое представление автора.

        Используется в админке и при отладке.
        """
        return self.name


class Category(models.Model):
    """
    Модель категории статьи.

    Категория позволяет сгруппировать статьи по тематике.
    """

    name = models.CharField(
        max_length=40,
        unique=True,
        verbose_name="Название категории",
        help_text="Краткое название категории, например: Новости, Обзор, Учебник.",
    )

    def __str__(self) -> str:
        """
        Возвращает название категории для человеко-читаемого вывода.
        """
        return self.name


class Tag(models.Model):
    """
    Модель тега статьи.

    Теги используются для дополнительной классификации статей.
    Одна статья может иметь несколько тегов, и один тег может
    относиться к нескольким статьям.
    """

    name = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Название тега",
        help_text="Краткое название тега, например: Django, Python, Новости.",
    )

    def __str__(self) -> str:
        """
        Возвращает название тега для человеко-читаемого вывода.
        """
        return self.name


class Article(models.Model):
    """
    Модель статьи в блоге.

    Содержит заголовок, текст, дату публикации, а также связи
    с автором, категорией и тегами.
    """

    title = models.CharField(
        max_length=200,
        verbose_name="Заголовок статьи",
        help_text="Краткий заголовок статьи.",
    )
    content = models.TextField(
        verbose_name="Содержимое статьи",
        help_text="Полный текст статьи.",
    )
    pub_date = models.DateTimeField(
        verbose_name="Дата публикации",
        help_text="Дата и время публикации статьи.",
    )
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="Автор",
        help_text="Автор, написавший статью.",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="Категория",
        help_text="Категория, к которой относится статья.",
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="articles",
        verbose_name="Теги",
        help_text="Теги, связанные со статьёй.",
        blank=True,
    )

    def __str__(self) -> str:
        """
        Возвращает строковое представление статьи.

        Для удобства отображает только заголовок статьи.
        """
        return self.title
