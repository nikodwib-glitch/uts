from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=120, default="Niko Dwi Bekti")
    role = models.CharField(max_length=80, default="Mahasiswa")
    major = models.CharField(max_length=100, default="Informatika")
    bio = models.TextField(
        default="Saya adalah mahasiswa yang tertarik pada dunia teknologi dan pengembangan website."
    )
    photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    instagram_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField(max_length=160)
    degree = models.CharField(max_length=120, blank=True)
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.institution


class Skill(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=80, blank=True)
    proficiency = models.PositiveSmallIntegerField(default=50)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    category = models.CharField(max_length=100, blank=True)
    technology = models.CharField(max_length=180, blank=True)
    project_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)

    def __str__(self):
        return self.title


class Experience(models.Model):
    organization = models.CharField(max_length=140)
    period = models.CharField(max_length=60, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.organization


class Certificate(models.Model):
    title = models.CharField(max_length=160)
    issuer = models.CharField(max_length=140)
    issue_date = models.CharField(max_length=60, blank=True)
    credential_url = models.URLField(blank=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.created_at:%d-%m-%Y}"


class StoredMedia(models.Model):
    name = models.CharField(max_length=500, primary_key=True)
    data = models.BinaryField()
    content_type = models.CharField(
        max_length=100,
        default="application/octet-stream",
    )
    size = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name