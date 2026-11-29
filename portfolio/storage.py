from django.apps import apps
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.urls import reverse


class DatabaseMediaStorage(Storage):

    def _model(self):
        return apps.get_model("portfolio", "StoredMedia")

    def _open(self, name, mode="rb"):
        if mode not in ("rb", "r"):
            raise ValueError("Mode penyimpanan tidak didukung.")

        model = self._model()

        try:
            item = model.objects.only("data").get(pk=name)
        except model.DoesNotExist as exc:
            raise FileNotFoundError(name) from exc

        return ContentFile(bytes(item.data), name=name)

    def _save(self, name, content):
        data = b"".join(content.chunks())

        content_type = (
            getattr(content, "content_type", None)
            or "application/octet-stream"
        )

        self._model().objects.update_or_create(
            pk=name,
            defaults={
                "data": data,
                "content_type": content_type,
                "size": len(data),
            },
        )

        return name

    def delete(self, name):
        self._model().objects.filter(pk=name).delete()

    def exists(self, name):
        return self._model().objects.filter(pk=name).exists()

    def size(self, name):
        return self._model().objects.values_list(
            "size", flat=True
        ).get(pk=name)

    def url(self, name):
        return reverse(
            "database_media",
            kwargs={"path": name},
        )