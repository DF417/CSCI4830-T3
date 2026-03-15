import django_tables2 as tables
from .models import Tasks

class TasksTable(tables.Table):
    selection = tables.CheckBoxColumn(accessor="pk") # checkboxes
    pretty_duration = tables.Column(verbose_name="Duration", orderable=False,)
    time_left = tables.Column(verbose_name="Time Left", orderable=False,)
    
    # custom column
    urgency = tables.TemplateColumn(
        verbose_name="Urgency",
        orderable=False,    # properties not orderable
        template_code='''
            <progress value="{{ record.urgency }}" max="6">
            </progress>
        ''',    # style="accent-color:{% if record.urgency <= 2 %}green{% elif record.urgency <= 4 %}yellow{% else %}red{% endif %};"
    )

    class Meta:
        model = Tasks
        template_name = "django_tables2/bootstrap5.html"
        fields = ("selection", "active", "name", "effort", "importance", "pretty_duration", "urgency", "time_left",)

class TodoTable(tables.Table):
    selection = tables.CheckBoxColumn(accessor="pk") # checkboxes
    
    class Meta:
        orderable=False
        model = Tasks
        template_name = "django_tables2/bootstrap5.html"
        fields = ("selection", "active", "id", "name", "effort", "due_date", "due_time", "importance", "estimated_duration",)

class EditTable(tables.Table):
    selection = tables.CheckBoxColumn(accessor="pk") # checkboxes
    
    class Meta:
        model = Tasks
        template_name = "django_tables2/bootstrap5.html"
        fields = ("selection", "active", "id", "name", "effort", "due_date", "due_time", "importance", "estimated_duration", "completed",)