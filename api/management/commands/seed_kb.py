from django.core.management.base import BaseCommand
from api.models import KBEntry


class Command(BaseCommand):
    help = 'Seed knowledge base with sample entries'

    def handle(self, *args, **kwargs):
        entries = [
            {
                'question': 'What is select_related in Django ORM?',
                'answer': 'select_related performs a SQL JOIN and fetches related objects in a single query, reducing database hits for ForeignKey relationships.',
                'category': 'database',
            },
            {
                'question': 'How does transaction.atomic() work?',
                'answer': 'transaction.atomic() wraps a block of code in a database transaction. If any exception occurs, all changes within the block are rolled back.',
                'category': 'database',
            },
            {
                'question': 'What is a JWT token?',
                'answer': 'A JSON Web Token is a compact, URL-safe token used for authentication. It contains encoded claims and is signed to verify integrity.',
                'category': 'api',
            },
            {
                'question': 'When should I use Q objects in Django?',
                'answer': 'Q objects allow complex lookups with OR, AND, and NOT operators in Django ORM queries, useful when filter conditions need to be combined dynamically.',
                'category': 'database',
            },
            {
                'question': 'What is prefetch_related?',
                'answer': 'prefetch_related performs a separate query for each relationship and joins them in Python, ideal for ManyToMany and reverse ForeignKey lookups.',
                'category': 'database',
            },
            {
                'question': 'How do Django signals work?',
                'answer': 'Signals allow decoupled applications to get notified when certain actions occur. post_save fires after a model instance is saved.',
                'category': 'framework',
            },
            {
                'question': 'What is the difference between REST and GraphQL?',
                'answer': 'REST uses fixed endpoints returning predefined data shapes. GraphQL uses a single endpoint where the client specifies exactly what data it needs.',
                'category': 'api',
            },
            {
                'question': 'How does AWS S3 work?',
                'answer': 'Amazon S3 is an object storage service. You store files as objects in buckets, accessible via HTTP. It supports versioning, lifecycle policies, and access control.',
                'category': 'cloud',
            },
            {
                'question': 'What is middleware in Django?',
                'answer': 'Middleware is a hook into Django request/response processing. Each middleware component processes requests before the view and responses after the view.',
                'category': 'framework',
            },
            {
                'question': 'What is database indexing?',
                'answer': 'An index is a data structure that speeds up read queries by allowing the database to find rows without scanning the entire table. Common types include B-tree and hash indexes.',
                'category': 'database',
            },
        ]
        for entry in entries:
            KBEntry.objects.get_or_create(
                question=entry['question'],
                defaults=entry
            )
        self.stdout.write(self.style.SUCCESS(f'Seeded {len(entries)} KB entries.'))