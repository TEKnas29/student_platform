from flask import request, jsonify

class BaseController:
    def __init__(self, app, service, schema, schema_many, base_url):
        self.service = service
        self.schema = schema
        self.schema_many = schema_many

        app.add_url_rule(base_url, f"create_{base_url}", self.create, methods=["POST"])
        app.add_url_rule(base_url, f"list_{base_url}", self.list_all, methods=["GET"])
        app.add_url_rule(f"{base_url}/<int:id>", f"get_{base_url}", self.get_one, methods=["GET"])
        app.add_url_rule(f"{base_url}/<int:id>", f"update_{base_url}", self.update, methods=["PUT"])
        app.add_url_rule(f"{base_url}/<int:id>", f"delete_{base_url}", self.delete, methods=["DELETE"])

    def create(self):
        obj = self.service.create(self.schema.load(request.get_json()))
        return self.schema.jsonify(obj), 201

    def list_all(self):
        objs = self.service.list_all()
        return self.schema_many.jsonify(objs)

    def get_one(self, id):
        obj = self.service.get(id)
        return self.schema.jsonify(obj)

    def update(self, id):
        obj = self.service.update(id, request.get_json())
        return self.schema.jsonify(obj)

    def delete(self, id):
        self.service.delete(id)
        return jsonify({"message": "deleted"})
