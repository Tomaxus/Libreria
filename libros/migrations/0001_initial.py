
import django.db.models.deletion
import django_mongodb_backend.fields
from django.db import migrations, models


class Migration(migrations.Migration):

    # Indica que esta es la primera migracion
    initial = True

    # No depende de otra migracion
    dependencies = []

    # Crea los modelos de la aplicacion
    operations = [

        # Crea el modelo de editoriales
        migrations.CreateModel(
            name='Editorial',
            fields=[
                # Identificador de la editorial
                ('id', django_mongodb_backend.fields.ObjectIdAutoField(primary_key=True, serialize=False)),

                # Nombre de la editorial
                ('nombre', models.CharField(max_length=100)),

                # Pais de la editorial
                ('pais', models.CharField(max_length=100)),
            ],
        ),

        # Crea el modelo de libros
        migrations.CreateModel(
            name='Libro',
            fields=[
                # Identificador del libro
                ('id', django_mongodb_backend.fields.ObjectIdAutoField(primary_key=True, serialize=False)),

                # Nombre del libro
                ('titulo', models.CharField(max_length=200)),

                # Año en que fue publicado
                ('anio', models.PositiveIntegerField()),

                # Numero de paginas del libro
                ('paginas', models.PositiveIntegerField()),

                # Ubicacion de la portada
                ('imagen', models.CharField(max_length=200)),

                # Editorial que publico el libro
                ('editorial', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='libros', to='libros.editorial')),
            ],
        ),
    ]
