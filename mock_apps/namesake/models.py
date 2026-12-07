"""
Models with the same class names as models in the ``example`` app.
"""
from django.conf import settings
from django.db import models

from config_models.models import ConfigurationModel


def changed_by_field():
    """
    ``changed_by`` with no reverse accessor, which would clash with the ``example`` app's.
    """
    return models.ForeignKey(
        settings.AUTH_USER_MODEL, editable=False, null=True, on_delete=models.PROTECT, related_name='+'
    )


class ExampleConfig(ConfigurationModel):
    """
    Same class name as ``example.ExampleConfig``, different table.
    """
    changed_by = changed_by_field()
    string_field = models.TextField()

    def __str__(self):
        return f"namesake.ExampleConfig(enabled={self.enabled}, string_field={self.string_field})"


class ExampleKeyedConfig(ConfigurationModel):
    """
    Same class name and ``KEY_FIELDS`` as ``example.ExampleKeyedConfig``, different table.
    """
    KEY_FIELDS = ('left', 'right', 'user')

    changed_by = changed_by_field()
    left = models.CharField(max_length=30)
    right = models.CharField(max_length=30)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='namesake_user')

    string_field = models.TextField()

    def __str__(self):
        return f"namesake.ExampleKeyedConfig(enabled={self.enabled}, left={self.left}, right={self.right})"
