# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../../LICENSE.md

from django.core.management.base import BaseCommand

from engine.retention import remove_what_is_due, send_removal_notices


# ✨ Written with AI assistance.
class Command(BaseCommand):
    help = (
        "Tell each participant whose data is due to be removed, 12 months after they finished, and remove those told "
        "at least 30 days ago who have not chosen to keep it (ticket 145). Run once a day: the chart's CronJob runs "
        "it in a deployed environment, when switched on, and locally it is run by hand."
    )

    def handle(self, *args, **options):
        told = send_removal_notices()
        removed = remove_what_is_due()
        self.stdout.write(f"Sent {told} removal notice{'' if told == 1 else 's'}; removed {removed}.")
