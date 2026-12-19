from django.contrib.auth.hashers import identify_hasher, make_password
from django.db import migrations, models


def hash_existing_passwords(apps, schema_editor):
    """Convert any plain-text admin passwords already in the database to hashes."""
    AdminUser = apps.get_model('results', 'AdminUser')
    for user in AdminUser.objects.all():
        try:
            identify_hasher(user.password)
        except ValueError:
            user.password = make_password(user.password)
            user.save(update_fields=['password'])


class Migration(migrations.Migration):

    dependencies = [
        ('results', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='adminuser',
            name='password',
            field=models.CharField(max_length=128),
        ),
        migrations.RunPython(hash_existing_passwords, migrations.RunPython.noop),
    ]
