from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

logs = []
log_id_counter = 1

class WorkoutList(Resource):
    def get(self):
        return logs

    def post(self):
        global log_id_counter
        data = request.get_json()
        if not isinstance(data["duration"], (int, float)) or data["duration"] <= 0:
            return {"error": "Invalid duration"}, 400
        log = {"id": log_id_counter, "user": data["user"], "type": data["type"], "duration": data["duration"]}
        logs.append(log)
        log_id_counter += 1
        return log, 201

class Workout(Resource):
    def put(self, id):
        data = request.get_json()
        for log in logs:
            if log["id"] == id:
                log.update(data)
                return log
        return {"error": "Workout not found"}, 404

    def delete(self, id):
        global logs
        logs = [l for l in logs if l["id"] != id]
        return {"message": "Workout deleted"}

class Summary(Resource):
    def get(self):
        total = sum(log["duration"] for log in logs)
        return {"total_duration": total}

api.add_resource(WorkoutList, "/workouts")
api.add_resource(Workout, "/workouts/<int:id>")
api.add_resource(Summary, "/summary")

if __name__ == "__main__":
    app.run()