from django.db import models

# Create your models here.
class user_info(models.Model):
    user_id = models.CharField(max_length=40, default='default user')
    password = models.CharField(max_length=30, default='default password')
    mode = models.IntegerField(default = 0)
    teller_id = models.IntegerField(default = 0)
    level = models.IntegerField(default = 0)
    language = models.IntegerField(default = 0)
    progress = models.IntegerField(default = 0)
    
class user_data(models.Model):
    username = models.CharField(max_length=40, default='default user')
    password = models.CharField(max_length=30, default='default password')
    
class leetcode_integrated(models.Model):
    qid = models.IntegerField(default = 0)
    title = models.CharField(max_length=50, default='default title')
    description = models.CharField(max_length=10000, default='default description')
    is_premium = models.IntegerField(default = 0)
    difficulty = models.CharField(max_length=10, default='defficulty')
    solution_link = models.CharField(max_length=60, default='default solution')
    accpetance_rate = models.FloatField(default=0.0)
    frequency = models.FloatField(default=0.0)
    url = models.CharField(max_length=60, default='default url')
    discuss_count = models.IntegerField(default = 0)
    accepted = models.CharField(max_length=10, default='default accepted')
    submissions = models.CharField(max_length=10, default='default submission')
    companies = models.CharField(max_length=1000, default='default companies')
    related_topics = models.CharField(max_length=500, default='related topics')
    likes = models.IntegerField(default = 0)
    dislikes = models.IntegerField(default = 0)
    rating = models.IntegerField(default = 0)
    asked_by_faang = models.IntegerField(default = 0)
    similar_questions = models.CharField(max_length=1000, default='similar questions')
    language = models.CharField(max_length=20, default='default language')
    answer = models.CharField(max_length=10000, default='default answer')
    Explanation = models.CharField(max_length=10000, default='default explanation')