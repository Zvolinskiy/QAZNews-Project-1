from django.db import models
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    
    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Краткое описание")
    content = models.TextField(verbose_name="Полный текст новости")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    image = models.ImageField(upload_to='posts/', verbose_name="Изображение (файл)", blank=True, null=True)
    image_url = models.URLField(max_length=500, verbose_name="Ссылка на картинку", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_hot = models.BooleanField(default=False, verbose_name="Горячая новость (в темный блок)")

    def __str__(self):
        return self.title

class Advertisement(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='ads/', verbose_name="Картинка рекламы (файл)", blank=True, null=True)
    image_url = models.URLField(max_length=500, verbose_name="Ссылка на баннер", blank=True, null=True)
    link = models.URLField(blank=True, null=True, verbose_name="Ссылка на рекламу (куда ведет)")

    def __str__(self):
        return self.title