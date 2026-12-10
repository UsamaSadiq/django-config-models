"""
config_models Django application initialization.
"""



from django.apps import AppConfig


class ExampleConfig(AppConfig):
    """
    Configuration for the config_models Django application.
    """

    name = 'example'
    default_auto_field = 'django.db.models.AutoField'
