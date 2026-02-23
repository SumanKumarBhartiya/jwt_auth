from django.db import models


class BaseModel(models.Model):
    """
    It's a base model that all other models inherit from. It has two fields, `created_at` and `updated_at`, that are
    automatically set to the current time when the model object is created and updated, respectively.
    It also has a `trash` field that is used to "soft delete" models
    """

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    trash = models.BooleanField(default=False, db_index=True)

    class Meta:
        abstract = True
