from django import forms
from .models import Profile, Education, Skill, Project, Experience, Certificate, ContactMessage

class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " input-control").strip()
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.setdefault("rows", 4)

class ProfileForm(StyledModelForm):
    class Meta:
        model = Profile
        fields = ["full_name", "role", "major", "bio", "photo", "email", "location", "instagram_url", "github_url"]

class EducationForm(StyledModelForm):
    class Meta:
        model = Education
        fields = "__all__"

class SkillForm(StyledModelForm):
    class Meta:
        model = Skill
        fields = "__all__"

    def clean_proficiency(self):
        value = self.cleaned_data["proficiency"]
        if not 0 <= value <= 100:
            raise forms.ValidationError("Persentase keahlian harus antara 0 dan 100.")
        return value

class ProjectForm(StyledModelForm):
    class Meta:
        model = Project
        fields = "__all__"

class ExperienceForm(StyledModelForm):
    class Meta:
        model = Experience
        fields = "__all__"

class CertificateForm(StyledModelForm):
    class Meta:
        model = Certificate
        fields = "__all__"

class ContactForm(StyledModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
