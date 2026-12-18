from django.db import migrations, models


class Migration(migrations.Migration):
    """✨ Whether the ratings a section ends in may be analysed, by section (ticket 144)."""

    dependencies = [
        ("engine", "0035_invitation_own_link_emailed_at"),
    ]

    operations = [
        migrations.AddField(
            model_name="response",
            name="ratings_shared",
            field=models.JSONField(default=dict),
        ),
    ]
