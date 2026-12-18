from django.db import migrations, models


class Migration(migrations.Migration):
    """✨ Data is removed 12 months after a participant finishes unless they choose to keep it (ticket 145): when
    they chose to, and when they were last told it is due to go."""

    dependencies = [
        ("access", "0007_forget_googles_name_and_picture"),
    ]

    operations = [
        migrations.AddField(model_name="account", name="keeps_data_since", field=models.DateTimeField(blank=True, null=True)),
        migrations.AddField(model_name="account", name="removal_notice_sent_at", field=models.DateTimeField(blank=True, null=True)),
    ]
