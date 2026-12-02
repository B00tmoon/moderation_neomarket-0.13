from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("moderation", "0004_admin_action_log"),
    ]

    operations = [
        migrations.AlterField(
            model_name="outgoingmoderationevent",
            name="card",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=models.SET_NULL,
                related_name="outgoing_events",
                to="moderation.moderationcard",
            ),
        ),
    ]
