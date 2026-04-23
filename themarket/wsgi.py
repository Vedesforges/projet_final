import os
import sys

try:
    from django.core.wsgi import get_wsgi_application
except ImportError as e:
    sys.stderr.write(f"Django module not found: {e}\n")
    raise

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'themarket.settings')
application = get_wsgi_application()
