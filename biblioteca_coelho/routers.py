# Envia los modelos de libros hacia MongoDB
class LibrosRouter:

    # Aplicaciones que usan MongoDB
    mongo_apps = {"libros"}

    # Decide donde buscar los datos
    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.mongo_apps:
            return "mongodb"
        return None

    # Decide donde guardar los datos
    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.mongo_apps:
            return "mongodb"
        return None

    # Decide donde crear las tablas o colecciones
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.mongo_apps:
            return db == "mongodb"
        return db == "default"
