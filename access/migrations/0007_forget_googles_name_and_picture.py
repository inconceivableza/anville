from django.db import migrations

KEPT_FROM_GOOGLE = ("sub", "email", "email_verified")


def forget(apps, schema_editor):
    """✨ Accounts made with Google before ticket 139 keep only who they are at Google and their address."""
    SocialAccount = apps.get_model("socialaccount", "SocialAccount")
    for account in SocialAccount.objects.all():
        kept = {claim: account.extra_data[claim] for claim in KEPT_FROM_GOOGLE if claim in account.extra_data}
        if kept != account.extra_data:
            account.extra_data = kept
            account.save(update_fields=["extra_data"])


class Migration(migrations.Migration):
    dependencies = [
        ("access", "0006_consent_paused_at"),
        ("socialaccount", "0006_alter_socialaccount_extra_data"),
    ]

    operations = [migrations.RunPython(forget, migrations.RunPython.noop)]
