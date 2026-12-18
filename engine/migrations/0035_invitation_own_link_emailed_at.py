from django.db import migrations, models


class Migration(migrations.Migration):
    """✨ When an observer last had their own link emailed to them, at their asking (ticket 135)."""

    dependencies = [
        ("engine", "0034_signup_church_website_and_size"),
    ]

    operations = [
        migrations.AddField(
            model_name="invitation",
            name="own_link_emailed_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
