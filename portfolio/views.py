from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404, HttpResponse
from django.views.decorators.http import require_GET
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import (
    Profile,
    Education,
    Skill,
    Project,
    Experience,
    Certificate,
    ContactMessage,
    StoredMedia,
)

from .forms import (
    ProfileForm,
    EducationForm,
    SkillForm,
    ProjectForm,
    ExperienceForm,
    CertificateForm,
    ContactForm,
)

MANAGERS = {
    "education": (Education, EducationForm, "Pendidikan"),
    "skills": (Skill, SkillForm, "Keahlian"),
    "projects": (Project, ProjectForm, "Proyek"),
    "experience": (Experience, ExperienceForm, "Pengalaman"),
    "certificates": (Certificate, CertificateForm, "Sertifikat"),
}


def get_profile():
    profile, _ = Profile.objects.get_or_create(pk=1)
    return profile


def shared(request, **extra):
    context = {"profile": get_profile()}
    context.update(extra)
    return context


def home(request):
    return render(
        request,
        "portfolio/home.html",
        shared(
            request,
            projects=Project.objects.all()[:3],
            skills=Skill.objects.all()[:6],
        ),
    )


def about(request):
    return render(
        request,
        "portfolio/about.html",
        shared(request),
    )


def education(request):
    return render(
        request,
        "portfolio/list.html",
        shared(
            request,
            title="Pendidikan",
            subtitle="Perjalanan akademik dan proses belajar.",
            items=Education.objects.all(),
            kind="education",
        ),
    )


def skills(request):
    return render(
        request,
        "portfolio/skills.html",
        shared(request, items=Skill.objects.all()),
    )


def projects(request):
    return render(
        request,
        "portfolio/projects.html",
        shared(request, items=Project.objects.all()),
    )


def experience(request):
    return render(
        request,
        "portfolio/list.html",
        shared(
            request,
            title="Pengalaman",
            subtitle="Pengalaman dan aktivitas yang membentuk proses berkembang.",
            items=Experience.objects.all(),
            kind="experience",
        ),
    )


def certificates(request):
    return render(
        request,
        "portfolio/list.html",
        shared(
            request,
            title="Sertifikat",
            subtitle="Sertifikasi, pelatihan, dan pencapaian.",
            items=Certificate.objects.all(),
            kind="certificates",
        ),
    )


def contact(request):
    form = ContactForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Pesan berhasil dikirim. Terima kasih sudah menghubungi saya.",
        )
        return redirect("contact")

    return render(
        request,
        "portfolio/contact.html",
        shared(request, form=form),
    )


def login_view(request):
    error = ""

    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password"),
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        error = "Username atau password tidak sesuai."

    return render(
        request,
        "portfolio/login.html",
        shared(request, error=error),
    )


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)

    return redirect("home")


@login_required
def dashboard(request):
    counts = {
        key: model.objects.count()
        for key, (model, _, _) in MANAGERS.items()
    }

    return render(
        request,
        "portfolio/dashboard.html",
        shared(
            request,
            counts=counts,
            messages_count=ContactMessage.objects.count(),
        ),
    )


@login_required
def profile_edit(request):
    form = ProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=get_profile(),
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profil berhasil diperbarui.")
        return redirect("dashboard")

    return render(
        request,
        "portfolio/form.html",
        shared(
            request,
            form=form,
            title="Edit Profil",
            back_url="dashboard",
        ),
    )


@login_required
def manage(request, kind):
    if kind not in MANAGERS:
        return redirect("dashboard")

    model, _, label = MANAGERS[kind]

    return render(
        request,
        "portfolio/manage.html",
        shared(
            request,
            items=model.objects.all(),
            kind=kind,
            label=label,
        ),
    )


@login_required
def edit_item(request, kind, pk=None):
    if kind not in MANAGERS:
        return redirect("dashboard")

    model, form_class, label = MANAGERS[kind]
    obj = get_object_or_404(model, pk=pk) if pk else None

    form = form_class(request.POST or None, instance=obj)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            f"Data {label.lower()} berhasil disimpan.",
        )
        return redirect("manage", kind=kind)

    title = ("Edit " if obj else "Tambah ") + label

    return render(
        request,
        "portfolio/form.html",
        shared(
            request,
            form=form,
            title=title,
            back_url="manage",
            back_kind=kind,
        ),
    )


@login_required
def delete_item(request, kind, pk):
    if kind not in MANAGERS:
        return redirect("dashboard")

    model, _, label = MANAGERS[kind]
    obj = get_object_or_404(model, pk=pk)

    if request.method == "POST":
        obj.delete()
        messages.success(
            request,
            f"Data {label.lower()} berhasil dihapus.",
        )
        return redirect("manage", kind=kind)

    return render(
        request,
        "portfolio/delete.html",
        shared(
            request,
            object=obj,
            kind=kind,
            label=label,
        ),
    )


@require_GET
def database_media(request, path):
    media = get_object_or_404(StoredMedia, pk=path)

    if not media.content_type.startswith("image/"):
        raise Http404("File tidak ditemukan.")

    response = HttpResponse(
        bytes(media.data),
        content_type=media.content_type,
    )

    response["X-Content-Type-Options"] = "nosniff"
    response["Cache-Control"] = "public, max-age=86400"

    return response