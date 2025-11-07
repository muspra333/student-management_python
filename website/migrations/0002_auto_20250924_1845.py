from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('website', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='regno',
            field=models.CharField(max_length=20, unique=True, default='TEMP'),
            preserve_default=False,
        ),
    ]
