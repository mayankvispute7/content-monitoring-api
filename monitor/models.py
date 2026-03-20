from django.db import models

class Keyword(models.Model):
    # A simple string field for the keyword name [cite: 23]
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class ContentItem(models.Model):
    # Fields to store the article's details [cite: 23]
    title = models.CharField(max_length=255)
    source = models.CharField(max_length=100) # e.g., 'mock', 'newsapi' [cite: 23]
    body = models.TextField()
    last_updated = models.DateTimeField()

    def __str__(self):
        return self.title

class Flag(models.Model):
    # These are the 3 status choices allowed by the assignment [cite: 23, 47, 48, 49]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('relevant', 'Relevant'),
        ('irrelevant', 'Irrelevant'),
    ]

    # ForeignKey means "Link this to another model". 
    # on_delete=models.CASCADE means if a Keyword is deleted, delete its Flags too.
    keyword = models.ForeignKey(Keyword, on_delete=models.CASCADE)
    content_item = models.ForeignKey(ContentItem, on_delete=models.CASCADE)
    
    score = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Flag: {self.keyword.name} in '{self.content_item.title}'"