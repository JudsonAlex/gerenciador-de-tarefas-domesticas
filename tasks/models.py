from django.db import models

from task_manager import settings


# Create your models here.
class Task(models.Model):
    """
    Representa uma tarefa no sistema.
    """

    class Priority(models.IntegerChoices):
        """Define os níveis de prioridade para uma tarefa."""

        LOW = 0, 'Baixa'
        MEDIUM = 1, 'Média'
        HIGH = 2, 'Alta'

    class Status(models.IntegerChoices):
        """Define os possíveis status de uma tarefa."""

        NOT_STARTED = 0, 'Não iniciado'
        DOING = 1, 'Fazendo'
        DONE = 2, 'Feito'
        DELAYED = 3, 'Atrasado'

    title = models.CharField(blank=False, null=False, verbose_name='título')
    description = models.TextField(verbose_name='descrição')
    date_limit = models.DateField(verbose_name='data limite')

    status = models.PositiveSmallIntegerField(
        choices=Status.choices, default=Status.NOT_STARTED, verbose_name='status'
    )
    priority = models.PositiveSmallIntegerField(
        choices=Priority.choices, default=Priority.LOW, verbose_name='prioridade'
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name='atribuir para',
    )

    class Meta:
        verbose_name = 'tarefa'
        verbose_name_plural = 'tarefas'

    def __str__(self):
        return self.title
