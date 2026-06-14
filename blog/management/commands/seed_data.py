import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import AuthorProfile, Tag, Post, Comment


class Command(BaseCommand):
    help = 'Генерує фейкові дані для тестування продуктивності'

    def handle(self, *args, **options):
        self.stdout.write("Очищення старої бази...")
        Comment.objects.all().delete()
        Post.objects.all().delete()
        Tag.objects.all().delete()
        AuthorProfile.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

        self.stdout.write("Генерація тегів та користувачів...")
        tags = [Tag.objects.create(name=f"Tag-{i}") for i in range(10)]

        users = []
        for i in range(50):
            user = User.objects.create_user(username=f"user_{i}", password="password123")
            AuthorProfile.objects.create(user=user, bio=f"Коротка біографія користувача {i}")
            users.append(user)

        self.stdout.write("Генерація постів та коментарів (це займе кілька секунд)...")
        for i in range(200):  # 200 постів
            author = random.choice(users)
            post = Post.objects.create(
                author=author,
                title=f"Пост про розробку №{i} від {author.username}",
                content="Якийсь дуже довгий текст для об'єму..."
            )
            # Додаємо випадкові теги
            post.tags.set(random.sample(tags, k=random.randint(1, 4)))

            # Додаємо від 2 до 5 коментарів на пост
            for _ in range(random.randint(2, 5)):
                Comment.objects.create(
                    post=post,
                    author=random.choice(users),
                    text="Чудова стаття! Дякую за контент."
                )

        self.stdout.write(self.style.SUCCESS('База успішно заповнена!'))
