from db import db

class BaseService:
    model = None

    def create(self, obj):
        db.session.add(obj)
        db.session.commit()
        return obj

    def list_all(self, **filters):
        return self.model.query.filter_by(**filters).all()

    def get(self, id):
        obj = self.model.query.get(id)
        if not obj:
            raise ValueError(f"{self.model.__name__} not found")
        return obj

    def update(self, id, data):
        obj = self.get(id)
        for k, v in data.items():
            setattr(obj, k, v)
        db.session.commit()
        return obj

    def delete(self, id):
        obj = self.get(id)
        db.session.delete(obj)
        db.session.commit()
        return obj
