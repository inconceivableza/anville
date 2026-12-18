from django.db import migrations


class Migration(migrations.Migration):
    """✨ What withdrawing did until ticket 140 is now the pause: the pathway waits and everything is kept. Withdrawing
    deletes the account, and its consents with it, so no row records one (ADR 0028)."""

    dependencies = [
        ("access", "0005_account_adult_confirmed_at"),
    ]

    operations = [
        migrations.RenameField(model_name="consent", old_name="withdrawn_at", new_name="paused_at"),
    ]
