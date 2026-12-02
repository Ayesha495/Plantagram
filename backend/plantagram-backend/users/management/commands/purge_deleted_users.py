from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone


class Command(BaseCommand):
    help = "Erase accounts whose deletion grace period has ended (ADR-096). Idempotent."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", help="Count only; delete nothing.")

    def handle(self, *args, dry_run=False, **options):
        cutoff = timezone.now() - timedelta(days=settings.ACCOUNT_DELETION_GRACE_DAYS)
        due = get_user_model().objects.filter(
            deletion_requested_at__isnull=False,
            deletion_requested_at__lte=cutoff,
            is_active=False,
        )
        count = due.count()
        if not dry_run:
            due.delete()
        verb = "Would purge" if dry_run else "Purged"
        self.stdout.write(f"{verb} {count} account(s).")
