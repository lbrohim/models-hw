from django.db import models

class NewsAuthorModel(models.Model):
    full_name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='authors/')
    bio = models.TextField()

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'news author'


class WeeklyNews(models.Model):
    topic = models.CharField(max_length=255)
    image = models.ImageField(upload_to='authors/')
    news = models.TextField()



class ActualNews(models.Model):
    image = models.ImageField(upload_to='recipes/')
    title = models.CharField(max_length=128)
    date = models.DateTimeField()
    topic = models.CharField(max_length=255)
    news = models.TextField()
    serving = models.PositiveSmallIntegerField(default=1)

    author = models.ForeignKey(
        NewsAuthorModel,
        on_delete=models.CASCADE,
        related_name='recipes'
    )


    def __str__(self):
        return self.title

